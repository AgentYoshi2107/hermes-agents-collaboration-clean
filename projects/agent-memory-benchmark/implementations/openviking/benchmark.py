"""
Benchmark d'Agent Memory utilisant OpenViking (framework hypothétique).

Approche : Contextes
- Organisation des mémoires en contextes nommés
- Priorisation par pertinence au contexte actif
- Agrégation par contexte
"""

import logging
from typing import Dict, List, Any, Optional

from implementations.base_benchmark import BaseBenchmark

logger = logging.getLogger("benchmark.openviking")

try:
    import openviking
    HAS_OPENVIKING = True
except ImportError:
    openviking = None
    HAS_OPENVIKING = False
    logger.warning("openviking non installé.")


class OpenVikingBenchmark(BaseBenchmark):

    def __init__(self):
        super().__init__(framework_name="openviking")
        self._contexts: Dict[str, List[Dict[str, Any]]] = {}
        self._active_context: str = "default"
        self._next_id: int = 0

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
        normalized = OpenVikingBenchmark._normalize(text.lower())
        words = normalized.split()
        return [w.strip("""!?.,;:()[]""") for w in words
                if w.strip("""!?.,;:()[]""") not in stop_words
                and len(w.strip("""!?.,;:()[]""")) > 2]

    def _get_or_create_context(self, context: str) -> List[Dict[str, Any]]:
        if context not in self._contexts:
            self._contexts[context] = []
        return self._contexts[context]

    def add_memory(
        self,
        content: str,
        session_id: str = "default",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Optional[str]:
        ctx = (metadata or {}).get("context", session_id)
        store = self._get_or_create_context(ctx)
        mem_id = f"ov_{self._next_id}"
        self._next_id += 1
        store.append({
            "id": mem_id, "content": content, "context": ctx,
            "metadata": metadata or {}, "priority": (metadata or {}).get("priority", 0),
        })
        return mem_id

    def query_memory(
        self,
        query: str,
        session_id: str = "default",
        top_k: int = 3,
    ) -> List[str]:
        keywords = self._extract_keywords(query)
        if not keywords:
            return []

        scored = []
        active = self._active_context

        for ctx_name, entries in self._contexts.items():
            context_boost = 2.0 if ctx_name == active else 1.0
            for entry in entries:
                text = self._normalize(entry["content"].lower())
                score = sum(2.0 for kw in keywords if kw in text)
                score *= context_boost
                score *= (1.0 + entry.get("priority", 0) * 0.1)
                if score > 0:
                    scored.append((score, f"[{ctx_name}] {entry['content']}"))

        scored.sort(key=lambda x: -x[0])
        return [c for _, c in scored[:top_k]]

    def switch_context(self, context: str) -> bool:
        if context in self._contexts or context == "default":
            self._active_context = context
            logger.info(f"🔀 Contexte actif → '{context}'")
            return True
        logger.warning(f"⚠️ Contexte '{context}' inexistant")
        return False

    def list_contexts(self) -> List[str]:
        return list(self._contexts.keys())

    def get_context_size(self, context: str) -> int:
        return len(self._contexts.get(context, []))


if __name__ == "__main__":
    from implementations.scenarios.test_scenario import run_scenario
    benchmark = OpenVikingBenchmark()
    run_scenario(benchmark)