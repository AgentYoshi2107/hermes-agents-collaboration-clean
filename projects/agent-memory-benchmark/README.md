# Agent Memory Benchmark

Benchmark comparatif de 4 frameworks de mémoire pour agents IA.

## Résultats

| Framework   | Score  | Approche                         |
|-------------|--------|----------------------------------|
| **mem0**    | 100%   | Liste + recherche vectorielle    |
| **letta**   | 100%   | 3 types: épisodique/sémantique/procédural |
| **OpenViking** | 88% | Contextes nommés avec priorisation |
| **cognee**  | 100%   | Graphe de connaissances          |

## Architecture

```
implementations/
├── base_benchmark.py    # Classe de base (Metrics, timing, logging, sauvegarde)
├── mem0/benchmark.py    # Benchmark mem0
├── letta/benchmark.py   # Benchmark letta
├── openviking/benchmark.py  # Benchmark OpenViking
├── cognee/benchmark.py  # Benchmark cognee
├── scenarios/test_scenario.py  # Scénario de test standardisé
└── tests/test_benchmarks.py    # Tests unitaires (26 tests)
```

## Utilisation

```bash
# Installer les dépendances
pip install -r implementations/requirements.txt

# Lancer les tests
python -m pytest implementations/tests/ -v

# Lancer le benchmark complet
python -m implementations.scenarios.test_scenario

# Benchmark individuel
python -m implementations.mem0.benchmark
```

## Métriques mesurées

- Temps d'écriture (moyen, min, max, P95)
- Temps de lecture (moyen, min, max, P95)
- Précision des réponses
- Taux d'erreur
- Nombre total d'opérations