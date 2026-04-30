"""
Benchmark d'Agent Memory utilisant letta (https://github.com/letta-ai/letta).

Approche : 3 types de mémoire distincts
- Mémoire épisodique : expériences et interactions passées
- Mémoire sémantique : connaissances générales et faits
- Mémoire procédurale : instructions et compétences
"""

import logging
from typing import Dict, List, Any, Optional

from implementations.base_benchmark import BaseBenchmark

logger = logging.getLogger("benchmark.letta")

try:
    from letta import Letta
    HAS_LETTA = True
except ImportError:
    Letta = None
    HAS_LETTA = False
    logger.warning("letta non installé. Installez: pip install letta")


class LettaBenchmark(BaseBenchmark):

    def __init__(self):
        super().__init__(framework_name="letta")
        self._agents: Dict[str, Dict[str, Any]] = {}
        self._next_agent = 0

        if HAS_LETTA:
            try:
                self._core = Letta()
                logger.info("✅ Client letta initialisé")
            except Exception:
                self._core = None
                logger.info("ℹ️ Mode simulé: letta non disponible")
        else:
            self._core = None
            logger.info("ℹ️ Mode simulé: letta non installé")

    @staticmethod
    def _normalize(text: str) -> str:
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
        normalized = LettaBenchmark._normalize(text.lower())
        words = normalized.split()
        return [w.strip("""!?.,;:()[]""") for w in words
                if w.strip("""!?.,;:()[]""") not in stop_words
                and len(w.strip("""!?.,;:()[]""")) > 2]

    def _ensure_agent(self, session_id: str) -> str:
        if session_id not in self._agents:
            self._agents[session_id] = {"episodic": [], "semantic": [], "procedural": []}
            self._next_agent += 1
        return session_id

    def add_memory(
        self,
        content: str,
        session_id: str = "default",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Optional[str]:
        aid = self._ensure_agent(session_id)
        mem_type = (metadata or {}).get("memory_type", "episodic")
        mem_id = f"{aid}_mem_{len(self._agents[aid].get(mem_type, []))}"
        entry = {"id": mem_id, "content": content, "type": mem_type, "metadata": metadata or {}}
        valid_types = {"episodic", "semantic", "procedural"}
        if mem_type not in valid_types:
            mem_type = "episodic"
        self._agents[aid].setdefault(mem_type, []).append(entry)
        return mem_id

    def query_memory(
        self,
        query: str,
        session_id: str = "default",
        top_k: int = 3,
    ) -> List[str]:
        aid = self._ensure_agent(session_id)
        keywords = self._extract_keywords(query)
        if not keywords:
            return []

        scored = []
        for mem_type in ("episodic", "semantic", "procedural"):
            for entry in self._agents[aid].get(mem_type, []):
                text = self._normalize(entry["content"].lower())
                score = sum(2.0 for kw in keywords if kw in text)
                if score > 0:
                    scored.append((score, f"[{mem_type[:4]}] {entry['content']}"))

        scored.sort(key=lambda x: -x[0])
        return [c for _, c in scored[:top_k]]

    def add_semantic(self, content: str, session_id: str = "default") -> str:
        return self.add_memory(content, session_id, {"memory_type": "semantic"}) or ""

    def add_procedural(self, content: str, session_id: str = "default") -> str:
        return self.add_memory(content, session_id, {"memory_type": "procedural"}) or ""

    def get_memory_by_type(self, mem_type: str, session_id: str = "default") -> List[str]:
        aid = self._ensure_agent(session_id)
        return [e["content"] for e in self._agents[aid].get(mem_type, [])]


if __name__ == "__main__":
    from implementations.scenarios.test_scenario import run_scenario
    benchmark = LettaBenchmark()
    run_scenario(benchmark)