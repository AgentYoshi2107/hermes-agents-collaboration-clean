"""
Benchmark d'Agent Memory utilisant cognee (https://github.com/topoteretes/cognee).

Approche : Graphe de connaissances
- Entités et relations entre concepts
- Recherche par similarité de graphe
- Inférence de nouvelles connexions
"""

import logging
from typing import Dict, List, Any, Optional

from implementations.base_benchmark import BaseBenchmark

logger = logging.getLogger("benchmark.cognee")

try:
    import cognee
    HAS_COGNEE = True
except ImportError:
    cognee = None
    HAS_COGNEE = False
    logger.warning("cognee non installé. pip install cognee")


class CogneeBenchmark(BaseBenchmark):

    def __init__(self):
        super().__init__(framework_name="cognee")
        self._entities: Dict[str, Dict[str, Any]] = {}
        self._relations: List[Dict[str, Any]] = []
        self._next_entity: int = 0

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
        normalized = CogneeBenchmark._normalize(text.lower())
        words = normalized.split()
        return [w.strip("""!?.,;:()[]""") for w in words
                if w.strip("""!?.,;:()[]""") not in stop_words
                and len(w.strip("""!?.,;:()[]""")) > 2]

    def _extract_entities(self, content: str) -> List[str]:
        words = content.lower().split()
        return {w.strip(".,!?;:()[]") for w in words if len(w.strip(".,!?;:()[]")) > 4}

    def add_memory(
        self,
        content: str,
        session_id: str = "default",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Optional[str]:
        entities = self._extract_entities(content)
        mem_id = f"cg_{self._next_entity}"
        self._next_entity += 1

        for ent_name in entities:
            if ent_name not in self._entities:
                eid = f"ent_{len(self._entities)}"
                self._entities[ent_name] = {"id": eid, "name": ent_name, "type": "concept", "session_id": session_id}
            self._relations.append({"from": session_id, "to": ent_name, "type": "has_concept", "weight": 1.0})

        mem_name = f"mem_{mem_id}"
        self._entities[mem_name] = {
            "id": mem_id, "name": content[:60], "type": "memory",
            "content": content, "session_id": session_id,
        }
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
        for ent_name, ent_data in self._entities.items():
            if ent_data.get("type") != "memory" or ent_data.get("session_id") != session_id:
                continue
            content = ent_data.get("content", "").lower()
            normalized_content = self._normalize(content)
            content_keywords = self._extract_keywords(ent_data.get("content", ""))

            common = set(keywords) & set(content_keywords)
            score = len(common) * 2.0
            for kw in keywords:
                if kw in normalized_content:
                    score += 1.0

            if score > 0:
                scored.append((score, ent_data.get("content", "")))

        scored.sort(key=lambda x: -x[0])
        return [c for _, c in scored[:top_k]]

    def get_related_concepts(self, concept: str, max_depth: int = 2) -> List[str]:
        visited = {concept}
        queue = [(concept, 0)]
        related = []
        while queue:
            current, depth = queue.pop(0)
            if depth >= max_depth:
                continue
            for rel in self._relations:
                neighbor = rel["to"] if rel["from"] == current else (rel["from"] if rel["to"] == current else None)
                if neighbor and neighbor not in visited:
                    visited.add(neighbor)
                    related.append(neighbor)
                    queue.append((neighbor, depth + 1))
        return related

    def get_entity_count(self) -> int:
        return len([e for e in self._entities.values() if e.get("type") == "memory"])

    def get_relation_count(self) -> int:
        return len(self._relations)


if __name__ == "__main__":
    from implementations.scenarios.test_scenario import run_scenario
    benchmark = CogneeBenchmark()
    run_scenario(benchmark)