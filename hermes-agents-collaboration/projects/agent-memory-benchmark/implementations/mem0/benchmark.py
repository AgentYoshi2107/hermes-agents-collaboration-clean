"""
Benchmark d'Agent Memory utilisant mem0 (https://github.com/mem0ai/mem0).

mem0 utilise une approche hybride :
- Embeddings vectoriels pour la recherche sémantique
- Stockage en base de données (par défaut: JSON, configurable vers Qdrant/Pinecone)
- API simple: add() / search() / get() / delete()
"""

import logging
from typing import Dict, List, Any, Optional

from implementations.base_benchmark import BaseBenchmark

logger = logging.getLogger("benchmark.mem0")

try:
    from mem0 import Memory
    HAS_MEM0 = True
except ImportError:
    Memory = None
    HAS_MEM0 = False
    logger.warning("mem0 non installé. Installez: pip install mem0ai")


class Mem0Benchmark(BaseBenchmark):

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(framework_name="mem0")
        self._config = config or {}
        self._memories: Dict[str, Dict[str, Any]] = {}
        self._next_id: int = 0

        if HAS_MEM0:
            try:
                self._client = Memory.from_config(self._config)
                logger.info("✅ Client mem0 initialisé")
            except Exception:
                self._client = None
                logger.info("ℹ️ Mode simulé: client mem0 échoué")
        else:
            self._client = None
            logger.info("ℹ️ Mode simulé: mem0 non installé")

        self._session_store: Dict[str, List[str]] = {}

    @staticmethod
    def _normalize(text: str) -> str:
        """Normalise les accents et caractères spéciaux."""
        reps = {
            'é': 'e', 'è': 'e', 'ê': 'e', 'ë': 'e',
            'à': 'a', 'â': 'a', 'ä': 'a',
            'ù': 'u', 'û': 'u', 'ü': 'u',
            'ô': 'o', 'ö': 'o', 'î': 'i', 'ï': 'i', 'ç': 'c',
            'É': 'E', 'È': 'E', 'Ê': 'E', 'Ë': 'E',
            'À': 'A', 'Â': 'A', 'Ä': 'A',
            'Ù': 'U', 'Û': 'U', 'Ü': 'U',
            'Ô': 'O', 'Ö': 'O', 'Î': 'I', 'Ï': 'I', 'Ç': 'C',
        }
        for a, p in reps.items():
            text = text.replace(a, p)
        return text

    @staticmethod
    def _extract_keywords(text: str) -> List[str]:
        """Extrait les mots-clés significatifs d'une requête."""
        stop_words = {
            "le", "la", "les", "des", "du", "un", "une", "de", "dans", "pour",
            "sur", "par", "avec", "est", "sont", "que", "qui", "quoi", "dont",
            "ou", "et", "au", "aux", "en", "se", "ce", "ces", "son", "sa",
            "ses", "leur", "leurs", "mon", "ma", "mes", "ton", "ta", "tes",
            "notre", "vos", "je", "tu", "il", "elle", "nous", "vous", "ils",
            "elles", "cet", "cette", "quel", "quelle", "quels", "quelles",
            "tout", "tous", "toute", "toutes", "plus", "moins", "très",
            "the", "a", "an", "in", "on", "at", "to", "for", "of", "by",
            "with", "and", "or", "is", "are", "was", "were", "be", "been",
            "has", "have", "had", "do", "does", "did", "will", "would",
            "could", "should", "may", "might", "can", "shall", "this",
            "that", "these", "those", "what", "which", "who", "whom",
            "how", "when", "where", "why",
        }
        normalized = Mem0Benchmark._normalize(text.lower())
        words = normalized.split()
        return [w.strip("""!?.,;:()[]""") for w in words
                if w.strip("""!?.,;:()[]""") not in stop_words
                and len(w.strip("""!?.,;:()[]""")) > 2]

    # ── Interface obligatoire ────────────────────────────────

    def add_memory(
        self,
        content: str,
        session_id: str = "default",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Optional[str]:
        if self._client is not None:
            try:
                result = self._client.add(content, user_id=session_id, metadata=metadata or {})
                return str(result.get("id", ""))
            except Exception as exc:
                logger.error(f"Erreur mem0.add: {exc}")
                return None

        mem_id = f"mem_{self._next_id}"
        self._next_id += 1
        self._memories[mem_id] = {
            "content": content,
            "session_id": session_id,
            "metadata": metadata or {},
        }
        if session_id not in self._session_store:
            self._session_store[session_id] = []
        self._session_store[session_id].append(mem_id)
        return mem_id

    def query_memory(
        self,
        query: str,
        session_id: str = "default",
        top_k: int = 3,
    ) -> List[str]:
        if self._client is not None:
            try:
                results = self._client.search(query, user_id=session_id, limit=top_k)
                return [r.get("memory", r.get("text", str(r))) for r in results]
            except Exception as exc:
                logger.error(f"Erreur mem0.search: {exc}")
                return []

        keywords = self._extract_keywords(query)
        if not keywords:
            return []

        mem_ids = self._session_store.get(session_id, list(self._memories.keys()))
        scored = []
        for mid in mem_ids:
            mem = self._memories.get(mid)
            if mem is None:
                continue
            text = self._normalize(mem["content"].lower())
            score = sum(2.0 for kw in keywords if kw in text)
            if score > 0:
                scored.append((score, mem["content"]))
        scored.sort(key=lambda x: -x[0])
        return [c for _, c in scored[:top_k]]

    # ── Opérations avancées ──────────────────────────────────

    def get_all_memories(self, session_id: Optional[str] = None) -> List[Dict[str, Any]]:
        if session_id:
            return [{"id": mid, **self._memories[mid]} for mid in self._session_store.get(session_id, []) if mid in self._memories]
        return [{"id": mid, **mem} for mid, mem in self._memories.items()]

    def update_memory(self, memory_id: str, content: str) -> bool:
        if memory_id in self._memories:
            self._memories[memory_id]["content"] = content
            return True
        return False

    def delete_memory(self, memory_id: str) -> bool:
        if memory_id in self._memories:
            session = self._memories[memory_id]["session_id"]
            if memory_id in self._session_store.get(session, []):
                self._session_store[session].remove(memory_id)
            del self._memories[memory_id]
            return True
        return False

    def count_memories(self, session_id: Optional[str] = None) -> int:
        if session_id:
            return len(self._session_store.get(session_id, []))
        return len(self._memories)


if __name__ == "__main__":
    from implementations.scenarios.test_scenario import run_scenario
    benchmark = Mem0Benchmark()
    run_scenario(benchmark)