"""
Classe de base pour tous les benchmarks de mémoire agent.

Fournit :
- Métriques standardisées (temps d'écriture/lecture, erreurs, précision)
- Wrappers avec timing automatique
- Sauvegarde des résultats en JSON
- Logging structuré
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
import json
import time
import logging
from dataclasses import dataclass, asdict, field
from pathlib import Path
import statistics

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%H:%M:%S"
)
logger = logging.getLogger("benchmark")


@dataclass
class Metrics:
    """Métriques standardisées pour tous les benchmarks."""
    precision: float = 0.0
    write_times: List[float] = field(default_factory=list)
    read_times: List[float] = field(default_factory=list)
    errors: int = 0
    total_writes: int = 0
    total_reads: int = 0
    total_questions: int = 0
    correct_answers: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class BaseBenchmark(ABC):
    """Classe de base abstraite pour tous les benchmarks de mémoire agent."""

    def __init__(self, framework_name: str):
        self.framework_name = framework_name
        self.metrics = Metrics()
        self._results_dir = (
            Path(__file__).resolve().parent.parent / "results"
        )
        self._results_dir.mkdir(parents=True, exist_ok=True)
        self.logger = logger

    # ── Interface à implémenter ──────────────────────────────

    @abstractmethod
    def add_memory(
        self,
        content: str,
        session_id: str = "default",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Optional[str]:
        """Ajoute une mémoire au framework. Retourne l'ID ou None."""
        ...

    @abstractmethod
    def query_memory(
        self,
        query: str,
        session_id: str = "default",
        top_k: int = 3,
    ) -> List[str]:
        """Recherche dans les mémoires. Retourne une liste de contenus."""
        ...

    # ── Wrappers avec timing ─────────────────────────────────

    def timed_add(
        self,
        content: str,
        session_id: str = "default",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Optional[str]:
        """Wrapper avec timing et gestion d'erreur pour add_memory."""
        start = time.perf_counter()
        try:
            result = self.add_memory(content, session_id=session_id, metadata=metadata)
            elapsed = time.perf_counter() - start
            self.metrics.write_times.append(elapsed)
            self.metrics.total_writes += 1
            self.logger.info(
                f"✓ Ajouté [{session_id}]: {content[:60]}... ({elapsed*1000:.1f}ms)"
            )
            return result
        except Exception as exc:
            self.metrics.errors += 1
            self.logger.error(f"✗ Erreur add_memory: {exc}")
            return None

    def timed_query(
        self,
        query: str,
        session_id: str = "default",
        top_k: int = 3,
    ) -> List[str]:
        """Wrapper avec timing et gestion d'erreur pour query_memory."""
        start = time.perf_counter()
        try:
            results = self.query_memory(query, session_id=session_id, top_k=top_k)
            elapsed = time.perf_counter() - start
            self.metrics.read_times.append(elapsed)
            self.metrics.total_reads += 1
            self.logger.info(
                f"✓ Requête [{session_id}] '{query[:40]}' → "
                f"{len(results)} résultats ({elapsed*1000:.1f}ms)"
            )
            return results
        except Exception as exc:
            self.metrics.errors += 1
            self.logger.error(f"✗ Erreur query_memory: {exc}")
            return []

    # ── Évaluation de précision ──────────────────────────────

    def evaluate_precision(
        self,
        questions: List[Dict[str, Any]],
        session_id: str = "default",
    ) -> float:
        """
        Pose une série de questions et évalue la précision.

        `questions` est une liste de dicts :
            {"query": str, "expected": str, "keywords": List[str]}
        La réponse est correcte si elle contient au moins un des keywords.
        """
        correct = 0
        total = len(questions)
        self.metrics.total_questions = total

        for idx, q in enumerate(questions, 1):
            results = self.timed_query(q["query"], session_id=session_id)
            all_text = " ".join(results).lower()
            is_correct = any(kw.lower() in all_text for kw in q.get("keywords", [q["expected"]]))
            if is_correct:
                correct += 1
                self.logger.info(
                    f"  ✓ Q{idx}: '{q['query'][:40]}' → correct"
                )
            else:
                self.logger.warning(
                    f"  ✗ Q{idx}: '{q['query'][:40]}' → incorrect "
                    f"(attendu: {q.get('keywords', [q['expected']])[:2]})"
                )

        self.metrics.correct_answers = correct
        self.metrics.precision = correct / total if total > 0 else 0.0
        self.logger.info(f"🎯 Précision: {correct}/{total} ({self.metrics.precision:.1%})")
        return self.metrics.precision

    # ── Rapport et sauvegarde ────────────────────────────────

    def compute_summary(self) -> Dict[str, Any]:
        """Calcule les métriques résumées (moyennes, P95, etc.)."""
        m = self.metrics
        ws = m.write_times or [0.0]
        rs = m.read_times or [0.0]

        def p95(data):
            return sorted(data)[int(len(data) * 0.95)]

        return {
            "framework": self.framework_name,
            "avg_write_ms": statistics.mean(ws) * 1000,
            "avg_read_ms": statistics.mean(rs) * 1000,
            "p95_write_ms": p95(ws) * 1000,
            "p95_read_ms": p95(rs) * 1000,
            "min_write_ms": min(ws) * 1000,
            "min_read_ms": min(rs) * 1000,
            "max_write_ms": max(ws) * 1000,
            "max_read_ms": max(rs) * 1000,
            "total_writes": m.total_writes,
            "total_reads": m.total_reads,
            "total_operations": m.total_writes + m.total_reads,
            "errors": m.errors,
            "error_rate": m.errors / max(m.total_writes + m.total_reads, 1),
            "precision": m.precision,
            "correct_answers": m.correct_answers,
            "total_questions": m.total_questions,
        }

    def save_results(self, extra: Optional[Dict[str, Any]] = None) -> str:
        """Sauvegarde les résultats en JSON et retourne le chemin."""
        data = {
            "framework": self.framework_name,
            "summary": self.compute_summary(),
            "raw_metrics": self.metrics.to_dict(),
        }
        if extra:
            data.update(extra)

        filepath = self._results_dir / f"{self.framework_name}_results.json"
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2, default=str)
        self.logger.info(f"✅ Résultats sauvegardés → {filepath}")
        return str(filepath)

    def print_report(self) -> None:
        """Affiche un rapport formaté dans la console."""
        s = self.compute_summary()
        sep = "─" * 50
        print(f"\n{sep}")
        print(f"  📊 Rapport — {s['framework']}")
        print(sep)
        print(f"  Précision         : {s['precision']:.1%}")
        print(f"  Questions         : {s['correct_answers']}/{s['total_questions']}")
        print(f"  Écriture (moyenne): {s['avg_write_ms']:.1f} ms")
        print(f"  Lecture  (moyenne): {s['avg_read_ms']:.1f} ms")
        print(f"  Écriture (P95)    : {s['p95_write_ms']:.1f} ms")
        print(f"  Lecture  (P95)    : {s['p95_read_ms']:.1f} ms")
        print(f"  Opérations        : {s['total_operations']}")
        print(f"  Erreurs           : {s['errors']}")
        print(f"{sep}\n")