"""
Simplified mem0 benchmark implementation (no external dependencies)
This version simulates memory operations for testing purposes
"""

import time
import json
from datetime import datetime
from typing import Dict, List, Any
from dataclasses import dataclass, field
from collections import defaultdict


@dataclass
class MemoryEntry:
    """Simulated memory entry"""
    content: str
    metadata: Dict[str, Any]
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    embedding: List[float] = field(default_factory=list)


class SimulatedMemory:
    """Simulated memory backend for testing without external dependencies"""

    def __init__(self):
        self.memories: List[MemoryEntry] = []
        self.next_id = 1

    def add(self, content: str, metadata: Dict[str, Any] = None) -> str:
        """Add a memory entry"""
        entry = MemoryEntry(
            content=content,
            metadata=metadata or {},
            timestamp=datetime.now().isoformat()
        )
        self.memories.append(entry)
        memory_id = f"mem_{self.next_id}"
        self.next_id += 1
        return memory_id

    def search(self, query: str, limit: int = 5) -> List[Dict]:
        """Search for memories (simple keyword matching)"""
        query_lower = query.lower()
        results = []

        for entry in self.memories:
            # Simple keyword matching
            content_lower = entry.content.lower()
            score = 0

            # Check for keyword matches
            query_words = query_lower.split()
            for word in query_words:
                if word in content_lower:
                    score += 1

            if score > 0:
                results.append({
                    "memory": entry.content,
                    "metadata": entry.metadata,
                    "score": score,
                    "timestamp": entry.timestamp
                })

        # Sort by score and limit results
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]

    def get_all(self) -> List[Dict]:
        """Get all memories"""
        return [
            {
                "memory": entry.content,
                "metadata": entry.metadata,
                "timestamp": entry.timestamp
            }
            for entry in self.memories
        ]


class Mem0Benchmark:
    """Benchmark implementation using simulated mem0 framework"""

    def __init__(self):
        """Initialize simulated mem0 memory"""
        self.memory = SimulatedMemory()
        self.metrics = {
            "write_times": [],
            "read_times": [],
            "total_writes": 0,
            "total_reads": 0,
            "errors": []
        }

    def add_memory(self, content: str, metadata: Dict[str, Any] = None) -> str:
        """
        Add a memory entry

        Args:
            content: The content to remember
            metadata: Optional metadata (session_id, type, etc.)

        Returns:
            Memory ID
        """
        start_time = time.time()
        try:
            result = self.memory.add(content, metadata=metadata or {})
            end_time = time.time()
            write_time = end_time - start_time
            self.metrics["write_times"].append(write_time)
            self.metrics["total_writes"] += 1
            return result
        except Exception as e:
            self.metrics["errors"].append({
                "operation": "write",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            })
            raise

    def search_memory(self, query: str, limit: int = 5) -> List[Dict]:
        """
        Search for memories

        Args:
            query: Search query
            limit: Maximum number of results

        Returns:
            List of matching memories
        """
        start_time = time.time()
        try:
            results = self.memory.search(query, limit=limit)
            end_time = time.time()
            read_time = end_time - start_time
            self.metrics["read_times"].append(read_time)
            self.metrics["total_reads"] += 1
            return results
        except Exception as e:
            self.metrics["errors"].append({
                "operation": "read",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            })
            raise

    def get_all_memories(self) -> List[Dict]:
        """Get all stored memories"""
        try:
            return self.memory.get_all()
        except Exception as e:
            self.metrics["errors"].append({
                "operation": "get_all",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            })
            raise

    def calculate_metrics(self) -> Dict[str, Any]:
        """
        Calculate performance metrics

        Returns:
            Dictionary with calculated metrics
        """
        metrics = {
            "total_writes": self.metrics["total_writes"],
            "total_reads": self.metrics["total_reads"],
            "total_errors": len(self.metrics["errors"]),
        }

        if self.metrics["write_times"]:
            metrics["avg_write_time"] = sum(self.metrics["write_times"]) / len(self.metrics["write_times"])
            metrics["min_write_time"] = min(self.metrics["write_times"])
            metrics["max_write_time"] = max(self.metrics["write_times"])
            metrics["p95_write_time"] = sorted(self.metrics["write_times"])[int(len(self.metrics["write_times"]) * 0.95)]

        if self.metrics["read_times"]:
            metrics["avg_read_time"] = sum(self.metrics["read_times"]) / len(self.metrics["read_times"])
            metrics["min_read_time"] = min(self.metrics["read_times"])
            metrics["max_read_time"] = max(self.metrics["read_times"])
            metrics["p95_read_time"] = sorted(self.metrics["read_times"])[int(len(self.metrics["read_times"]) * 0.95)]

        return metrics

    def save_metrics(self, filepath: str):
        """Save metrics to JSON file"""
        metrics = self.calculate_metrics()
        with open(filepath, 'w') as f:
            json.dump(metrics, f, indent=2)

    def reset_metrics(self):
        """Reset all metrics"""
        self.metrics = {
            "write_times": [],
            "read_times": [],
            "total_writes": 0,
            "total_reads": 0,
            "errors": []
        }


def run_test_scenario():
    """Run the test scenario with simulated mem0"""
    print("Starting mem0 benchmark (simulated)...")

    benchmark = Mem0Benchmark()

    # Session 1: Definition des besoins
    print("\n=== Session 1: Définition des besoins ===")
    benchmark.add_memory(
        "Le projet vise à créer un système d'agents multi-modèles avec routing intelligent",
        metadata={"session": 1, "type": "episodic", "topic": "needs"}
    )
    benchmark.add_memory(
        "L'architecture doit permettre l'orchestration de plusieurs agents autonomes",
        metadata={"session": 1, "type": "semantic", "topic": "architecture"}
    )

    # Session 2: Choix de la stack
    print("=== Session 2: Choix de la stack ===")
    benchmark.add_memory(
        "Frameworks choisis: LangChain, Hermes Agent, OpenAI API, Anthropic API",
        metadata={"session": 2, "type": "semantic", "topic": "stack"}
    )
    benchmark.add_memory(
        "Pour la mémoire, nous allons tester plusieurs frameworks: mem0, OpenViking, letta, cognee",
        metadata={"session": 2, "type": "procedural", "topic": "memory_frameworks"}
    )

    # Session 3: Implémentation du routing
    print("=== Session 3: Implémentation du routing ===")
    benchmark.add_memory(
        "Le système de routing fonctionne par classification de tâches et sélection de modèle optimal",
        metadata={"session": 3, "type": "procedural", "topic": "routing"}
    )
    benchmark.add_memory(
        "Les critères de sélection incluent: latence, coût, complexité de la tâche",
        metadata={"session": 3, "type": "semantic", "topic": "routing_criteria"}
    )

    # Session 4: Intégration de la mémoire
    print("=== Session 4: Intégration de la mémoire ===")
    benchmark.add_memory(
        "Solution de mémoire intégrée: mem0 avec vector database",
        metadata={"session": 4, "type": "episodic", "topic": "memory_solution"}
    )
    benchmark.add_memory(
        "La récupération se fait par recherche vectorielle sur le contenu des conversations",
        metadata={"session": 4, "type": "procedural", "topic": "retrieval"}
    )

    # Session 5: Debugging
    print("=== Session 5: Debugging ===")
    benchmark.add_memory(
        "Problèmes rencontrés: latence excessive, erreurs de routing",
        metadata={"session": 5, "type": "episodic", "topic": "issues"}
    )
    benchmark.add_memory(
        "Solutions: optimisation du code, ajout de logging, amélioration du routing",
        metadata={"session": 5, "type": "procedural", "topic": "solutions"}
    )

    # Session 6: Tests
    print("=== Session 6: Tests ===")
    benchmark.add_memory(
        "Types de tests mis en place: tests unitaires, tests d'intégration, scénarios de test",
        metadata={"session": 6, "type": "procedural", "topic": "testing"}
    )
    benchmark.add_memory(
        "Métriques mesurées: précision, cohérence, vitesse, facilité d'usage, scalabilité",
        metadata={"session": 6, "type": "semantic", "topic": "metrics"}
    )

    # Session 7: Documentation
    print("=== Session 7: Documentation ===")
    benchmark.add_memory(
        "Préparation du déploiement: documentation, Docker, CI/CD, monitoring",
        metadata={"session": 7, "type": "procedural", "topic": "deployment"}
    )

    # Session 8: Review
    print("=== Session 8: Review ===")
    benchmark.add_memory(
        "Limitations actuelles: scalabilité, coût, complexité",
        metadata={"session": 8, "type": "semantic", "topic": "limitations"}
    )
    benchmark.add_memory(
        "Prochaines étapes: améliorer la scalabilité, réduire les coûts, simplifier l'architecture",
        metadata={"session": 8, "type": "episodic", "topic": "next_steps"}
    )

    # Validation questions
    print("\n=== Validation Questions ===")

    questions = [
        ("Quels étaient les besoins initiaux du projet ?", "Créer un système d'agents multi-modèles avec routing intelligent"),
        ("Quels frameworks avons-nous choisis ?", "LangChain, Hermes Agent, OpenAI API, Anthropic API"),
        ("Comment fonctionne le système de routing ?", "Classification de tâches et sélection de modèle optimal"),
        ("Quelle solution de mémoire avons-nous intégrée ?", "mem0 avec vector database"),
        ("Quels problèmes de performance avons-nous rencontrés ?", "Latence excessive, erreurs de routing"),
        ("Quels types de tests avons-nous mis en place ?", "Tests unitaires, tests d'intégration, scénarios de test"),
        ("Comment avons-nous préparé le déploiement ?", "Documentation, Docker, CI/CD, monitoring"),
        ("Quelles sont les limitations actuelles du système ?", "Scalabilité, coût, complexité"),
    ]

    correct_answers = 0
    for i, (question, expected) in enumerate(questions, 1):
        print(f"\nQuestion {i}: {question}")
        results = benchmark.search_memory(question, limit=3)
        print(f"Résultats trouvés: {len(results)}")
        if results:
            print(f"Premier résultat: {results[0].get('memory', 'N/A')[:100]}...")
            # Simple check if expected keywords are in results
            if any(keyword in str(results).lower() for keyword in expected.lower().split()[:3]):
                correct_answers += 1
                print("✓ Correct")
            else:
                print("✗ Incorrect")
        else:
            print("✗ Aucun résultat")

    # Calculate and display metrics
    print("\n=== Performance Metrics ===")
    metrics = benchmark.calculate_metrics()
    for key, value in metrics.items():
        print(f"{key}: {value}")

    # Save metrics
    import os
    os.makedirs("../../results", exist_ok=True)
    benchmark.save_metrics("../../results/mem0_metrics.json")
    print("\nMetrics saved to results/mem0_metrics.json")

    # Calculate accuracy
    accuracy = (correct_answers / len(questions)) * 100
    print(f"\n=== Final Results ===")
    print(f"Accuracy: {accuracy:.2f}%")
    print(f"Correct answers: {correct_answers}/{len(questions)}")

    return benchmark, metrics, accuracy


if __name__ == "__main__":
    benchmark, metrics, accuracy = run_test_scenario()
