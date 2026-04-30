# OpenViking Implementation

This directory contains the benchmark implementation using the OpenViking framework.

## Installation

```bash
pip install openviking
# Nécessite une base de données (PostgreSQL, etc.)
```

## Usage

Run the benchmark:

```bash
python benchmark.py
```

## Implementation Details

### OpenVikingBenchmark Class

The main class that handles all OpenViking operations:

- `add_memory(content, metadata)`: Add a memory entry
- `search_memory(query, limit)`: Search for memories
- `get_all_memories()`: Get all stored memories
- `calculate_metrics()`: Calculate performance metrics
- `save_metrics(filepath)`: Save metrics to JSON file

### Metrics Tracked

- **Write times**: Time taken to add memories
- **Read times**: Time taken to search memories
- **Total operations**: Count of writes and reads
- **Errors**: List of any errors encountered

### Test Scenario

The benchmark runs through 8 sessions simulating the development of a multi-model agent system:

1. Definition of needs
2. Stack selection
3. Routing implementation
4. Memory integration
5. Debugging
6. Testing
7. Documentation
8. Review

Each session adds multiple memories with different types (episodic, semantic, procedural).

### Validation

After adding all memories, the benchmark asks 8 validation questions to test memory recall:

- Episodic memory: Past events and conversations
- Semantic memory: Concepts and relationships
- Procedural memory: How to do things

### Results

Results are saved to `results/openviking_metrics.json` and include:

- Average, min, max, and P95 write/read times
- Total operations count
- Error count
- Accuracy percentage

## Notes

- OpenViking est une base de données contextuelle pour agents autonomes
- Paradigme de système de fichiers pour la gestion du contexte
- Optimisé pour les agents autonomes complexes
- Bonne scalabilité
- Architecture moderne
