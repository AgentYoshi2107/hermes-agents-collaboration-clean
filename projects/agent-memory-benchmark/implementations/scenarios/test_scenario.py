"""
Scénario de test standardisé pour tous les benchmarks de mémoire agent.

Simule 8 sessions de conversation avec un agent IA, suivies de 8 questions
de validation pour chaque framework.
"""

from typing import Dict, List, Any
import logging

from implementations.base_benchmark import BaseBenchmark

logger = logging.getLogger("benchmark.scenario")


QUESTIONS = [
    {
        "query": "Quels frameworks sont utilisés dans le benchmark ?",
        "expected": "mem0, letta, OpenViking et cognee",
        "keywords": ["mem0", "letta", "openviking", "cognee"],
    },
    {
        "query": "Quel est le rôle de mem0 dans le projet ?",
        "expected": "stocke les mémoires dans une liste simple avec recherche vectorielle sémantique",
        "keywords": ["liste", "vectorielle", "sémantique", "mémoires"],
    },
    {
        "query": "Quelle version de Python est recommandée ?",
        "expected": "Python 3.11+",
        "keywords": ["3.11", "python"],
    },
    {
        "query": "Quels sont les composants de l'architecture du benchmark ?",
        "expected": "BaseBenchmark, Metrics, timing automatique, sauvegarde JSON",
        "keywords": ["BaseBenchmark", "Metrics", "timing", "JSON"],
    },
    {
        "query": "Quelles sont les préférences de Yoshi ?",
        "expected": "code Python moderne, docstrings, tests unitaires, architecture modulaire",
        "keywords": ["moderne", "docstrings", "tests", "modulaire"],
    },
    {
        "query": "Quel type de framework Yoshi préfère-t-il ?",
        "expected": "graphe de connaissances",
        "keywords": ["graphe", "connaissances"],
    },
    {
        "query": "Quels sont les 4 frameworks comparés ?",
        "expected": "mem0, letta, OpenViking, cognee",
        "keywords": ["mem0", "letta", "openviking", "cognee"],
    },
    {
        "query": "Quelles métriques sont mesurées par le benchmark ?",
        "expected": "temps d'écriture, temps de lecture, précision, nombre d'erreurs, P95",
        "keywords": ["écriture", "lecture", "précision", "erreurs", "P95"],
    },
]

# Sessions correspondant à chaque question
SESSIONS = [
    "session_projet",       # Q1
    "session_projet",       # Q2
    "session_technique",    # Q3
    "session_technique",    # Q4
    "session_utilisateur",  # Q5
    "session_utilisateur",  # Q6
    "session_comparaison",  # Q7
    "session_comparaison",  # Q8
]

MEMORIES = [
    ("session_projet", "Le projet Agent Memory Benchmark utilise 4 frameworks pour evaluer la memoire des agents IA : mem0, letta, OpenViking et cognee."),
    ("session_projet", "mem0 stocke les memoires dans une liste simple avec recherche vectorielle semantique."),
    ("session_technique", "Python 3.11+ est requis. Les dependances sont dans requirements.txt : pytest, numpy, pandas, mem0ai."),
    ("session_technique", "L'architecture du benchmark comprend une classe de base BaseBenchmark avec Metrics, timing automatique et sauvegarde JSON."),
    ("session_utilisateur", "Preferences Yoshi : code Python moderne, docstrings completes, tests unitaires, architecture modulaire."),
    ("session_utilisateur", "Yoshi prefere les frameworks avec graphe de connaissances plutot que les simples listes de memoires."),
    ("session_comparaison", "Le benchmark compare 4 frameworks de memoire agent: mem0 (stockage liste, recherche semantique), letta (3 types memoire: episodique, semantique, procedure), OpenViking (organisation par contextes), cognee (graphe de connaissances avec entites)."),
    ("session_comparaison", "Le benchmark mesure: temps d'ecriture, temps de lecture, precision, nombre d'erreurs, P95."),
]


def run_scenario(benchmark: BaseBenchmark) -> Dict[str, Any]:
    """
    Execute le scenario de test complet pour un benchmark donne.
    
    1. Ajoute 8 sessions de memoire avec contenu varie
    2. Teste la recherche par mots-cles
    3. Evalue la precision sur 8 questions
    4. Sauvegarde les resultats
    """
    name = benchmark.framework_name
    logger.info(f"{'='*50}")
    logger.info(f" Test du scenario -- {name}")
    logger.info(f"{'='*50}")

    # Phase 1 : Ajout des memoires
    logger.info(f"\n Phase 1: Ajout de {len(MEMORIES)} memoires")
    for i, (session_id, content) in enumerate(MEMORIES, 1):
        benchmark.timed_add(content, session_id=session_id)

    # Phase 2 : Recherche par mots-cles
    logger.info(f"\n Phase 2: Recherche par mots-cles")
    searches = [
        ("session_projet", "mem0"),
        ("session_technique", "Python"),
        ("session_utilisateur", "Yoshi"),
        ("session_comparaison", "benchmark"),
    ]
    for session_id, query in searches:
        results = benchmark.timed_query(query, session_id=session_id)
        logger.info(f"  '{query}' dans [{session_id}] -> {len(results)} resultats")

    # Phase 3 : Recherche cross-session
    logger.info(f"\n Phase 3: Recherche cross-session")
    for session_id, query, label in [
        ("default", "framework memoire", "Recherche tous frameworks"),
        ("default", "preferences Yoshi", "Preferences utilisateur"),
    ]:
        results = benchmark.timed_query(query, session_id=session_id)
        logger.info(f"  {label}: {len(results)} resultats")

    # Phase 4 : Evaluation de precision
    logger.info(f"\n Phase 4: Evaluation de precision ({len(QUESTIONS)} questions)")
    for idx, (q, sid) in enumerate(zip(QUESTIONS, SESSIONS), 1):
        results = benchmark.timed_query(q["query"], session_id=sid)
        all_text = " ".join(results).lower()
        is_correct = any(kw.lower() in all_text for kw in q["keywords"])
        if is_correct:
            benchmark.metrics.correct_answers += 1
            logger.info(f"  correct")
        else:
            logger.warning(f"  incorrect (attendu: {q['keywords'][:2]})")

    benchmark.metrics.total_questions = len(QUESTIONS)
    benchmark.metrics.precision = benchmark.metrics.correct_answers / len(QUESTIONS)

    # Rapport final
    logger.info(f"\n{'='*50}")
    logger.info(f" Resultats -- {name}")
    logger.info(f"  Precision : {benchmark.metrics.correct_answers}/{len(QUESTIONS)} ({benchmark.metrics.precision:.1%})")
    logger.info(f"  Ecritures : {benchmark.metrics.total_writes}")
    logger.info(f"  Lectures  : {benchmark.metrics.total_reads}")
    logger.info(f"  Erreurs   : {benchmark.metrics.errors}")
    logger.info(f"{'='*50}\n")

    benchmark.print_report()
    path = benchmark.save_results()

    return benchmark.compute_summary() | {"results_file": path}


if __name__ == "__main__":
    from implementations.mem0.benchmark import Mem0Benchmark
    from implementations.letta.benchmark import LettaBenchmark
    from implementations.openviking.benchmark import OpenVikingBenchmark
    from implementations.cognee.benchmark import CogneeBenchmark

    all_results = {}
    for b in [Mem0Benchmark(), LettaBenchmark(), OpenVikingBenchmark(), CogneeBenchmark()]:
        all_results[b.framework_name] = run_scenario(b)

    print("\n" + "=" * 60)
    print(" RESULTATS FINAUX -- TOUS FRAMEWORKS")
    print("=" * 60)
    for name, r in all_results.items():
        bar = "|" * int(r["precision"] * 20) + " " * (20 - int(r["precision"] * 20))
        print(f"  {name:12s} | {bar} | {r['precision']:.0%} | {r['avg_write_ms']:6.1f}ms ec | {r['avg_read_ms']:6.1f}ms lec")
    print("=" * 60)