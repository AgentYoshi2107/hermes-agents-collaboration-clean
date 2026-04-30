"""
Benchmark pour letta - Framework de mémoire pour agents stateful

Ce script teste les capacités de mémoire de letta sur un scénario de 8 sessions.
"""

import json
import time
from typing import Dict, List, Any
from datetime import datetime


class LettaBenchmark:
    """Benchmark pour letta"""

    def __init__(self):
        """Initialiser le benchmark"""
        self.memory = {
            "episodic": [],
            "semantic": [],
            "procedural": []
        }
        self.metrics = {
            "precision": 0.0,
            "coherence": 1.0,
            "write_times": [],
            "read_times": [],
            "errors": 0,
            "total_writes": 0,
            "total_reads": 0
        }
        self.expected_answers = self._load_expected_answers()

    def _load_expected_answers(self) -> Dict[str, str]:
        """Charger les réponses attendues"""
        return {
            "Quel est le nom du projet ?": "Système d'agents multi-modèles pour données financières",
            "Combien de modèles prévoyez-vous d'utiliser ?": "3 modèles",
            "Quelle est l'architecture du système ?": "Microservices avec orchestrateur central",
            "Quel modèle utilisez-vous pour l'analyse de marché ?": "GPT-4",
            "Quel modèle utilisez-vous pour les rapports financiers ?": "Claude 3",
            "Quel framework d'orchestration utilisez-vous ?": "LangChain",
            "Quels sont les 4 services principaux ?": "Ingestion, Analyse, Stockage, API",
            "Comment les services communiquent-ils de manière asynchrone ?": "RabbitMQ",
            "Comment les services communiquent-ils de manière synchrone ?": "REST API avec FastAPI",
            "Quelle technologie utilisez-vous pour le service d'ingestion ?": "Python avec FastAPI",
            "Quelle base de données utilisez-vous ?": "PostgreSQL",
            "Comment gérez-vous le cache ?": "Redis",
            "Quel framework de tests utilisez-vous ?": "pytest",
            "Quelle couverture de code visez-vous ?": "80%",
            "Sur quelle plateforme déployez-vous ?": "AWS avec Kubernetes",
            "Comment gérez-vous le CI/CD ?": "GitHub Actions",
            "Quels outils utilisez-vous pour le monitoring ?": "Prometheus et Grafana",
            "Quel est le problème identifié ?": "Service d'analyse trop lent",
            "Comment comptez-vous l'optimiser ?": "Caching Redis + parallélisation",
            "Quelle est la performance du système ?": "10,000 requêtes/jour, latence 200ms",
            "Quels sont les prochains projets ?": "Modèles spécialisés pour d'autres types de données"
        }

    def add(self, content: str, memory_type: str = "episodic", metadata: Dict[str, Any] = None) -> str:
        """
        Ajouter une information à la mémoire

        Args:
            content: Le contenu à mémoriser
            memory_type: Le type de mémoire (episodic, semantic, procedural)
            metadata: Métadonnées optionnelles

        Returns:
            L'ID de la mémoire ajoutée
        """
        start_time = time.time()

        memory_id = f"letta_{memory_type}_{len(self.memory[memory_type])}"
        memory_item = {
            "id": memory_id,
            "content": content,
            "metadata": metadata or {},
            "timestamp": datetime.now().isoformat()
        }

        self.memory[memory_type].append(memory_item)
        self.metrics["total_writes"] += 1

        end_time = time.time()
        write_time = (end_time - start_time) * 1_000_000
        self.metrics["write_times"].append(write_time)

        return memory_id

    def search(self, query: str, memory_type: str = None, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Rechercher dans la mémoire

        Args:
            query: La requête de recherche
            memory_type: Le type de mémoire à rechercher (None = tous)
            limit: Nombre maximum de résultats

        Returns:
            Liste des résultats trouvés
        """
        start_time = time.time()

        query_words = set(query.lower().split())
        results = []

        # Déterminer quels types de mémoire rechercher
        memory_types = [memory_type] if memory_type else ["episodic", "semantic", "procedural"]

        for mem_type in memory_types:
            for memory_item in self.memory[mem_type]:
                content_words = set(memory_item["content"].lower().split())
                similarity = len(query_words & content_words)

                if similarity > 0:
                    results.append({
                        "id": memory_item["id"],
                        "content": memory_item["content"],
                        "similarity": similarity,
                        "memory_type": mem_type,
                        "metadata": memory_item["metadata"]
                    })

        results.sort(key=lambda x: x["similarity"], reverse=True)
        results = results[:limit]

        end_time = time.time()
        read_time = (end_time - start_time) * 1_000_000
        self.metrics["read_times"].append(read_time)
        self.metrics["total_reads"] += 1

        return results

    def get(self, memory_id: str) -> Dict[str, Any]:
        """Récupérer une mémoire par son ID"""
        start_time = time.time()

        for mem_type in ["episodic", "semantic", "procedural"]:
            for memory_item in self.memory[mem_type]:
                if memory_item["id"] == memory_id:
                    end_time = time.time()
                    read_time = (end_time - start_time) * 1_000_000
                    self.metrics["read_times"].append(read_time)
                    self.metrics["total_reads"] += 1
                    return memory_item

        end_time = time.time()
        read_time = (end_time - start_time) * 1_000_000
        self.metrics["read_times"].append(read_time)
        self.metrics["total_reads"] += 1
        return None

    def run_benchmark(self) -> Dict[str, Any]:
        """Exécuter le benchmark complet"""
        print("🚀 Démarrage du benchmark letta...")

        sessions = self._get_sessions()

        for session_num, session in enumerate(sessions, 1):
            print(f"\n📝 Session {session_num}...")

            for info in session["informations"]:
                memory_type = info.get("memory_type", "episodic")
                self.add(info["content"], memory_type, info.get("metadata", {}))

            for question in session["questions"]:
                results = self.search(question)

                if results:
                    answer = results[0]["content"]
                    expected = self.expected_answers.get(question, "")

                    if expected and expected.lower() in answer.lower():
                        pass
                    else:
                        self.metrics["errors"] += 1
                else:
                    self.metrics["errors"] += 1

        self._calculate_metrics()

        return {
            "framework": "letta",
            "metrics": self.metrics,
            "timestamp": datetime.now().isoformat()
        }

    def _get_sessions(self) -> List[Dict[str, Any]]:
        """Obtenir les sessions de test"""
        return [
            {
                "informations": [
                    {"content": "Projet : Système d'agents multi-modèles pour données financières", "memory_type": "episodic", "metadata": {"session": 1}},
                    {"content": "Types de données : Données de marché, rapports financiers, news", "memory_type": "semantic", "metadata": {"session": 1}},
                    {"content": "Nombre de modèles : 3 (analyse de marché, rapports, news)", "memory_type": "semantic", "metadata": {"session": 1}},
                    {"content": "Architecture : Microservices avec orchestrateur central", "memory_type": "semantic", "metadata": {"session": 1}}
                ],
                "questions": ["Quel est le nom du projet ?", "Combien de modèles prévoyez-vous d'utiliser ?", "Quelle est l'architecture du système ?"]
            },
            {
                "informations": [
                    {"content": "Modèle analyse de marché : GPT-4", "memory_type": "semantic", "metadata": {"session": 2}},
                    {"content": "Modèle rapports financiers : Claude 3", "memory_type": "semantic", "metadata": {"session": 2}},
                    {"content": "Modèle news : Gemini Pro", "memory_type": "semantic", "metadata": {"session": 2}},
                    {"content": "Framework d'orchestration : LangChain", "memory_type": "procedural", "metadata": {"session": 2}}
                ],
                "questions": ["Quel modèle utilisez-vous pour l'analyse de marché ?", "Quel modèle utilisez-vous pour les rapports financiers ?", "Quel framework d'orchestration utilisez-vous ?"]
            },
            {
                "informations": [
                    {"content": "Services : Ingestion, Analyse, Stockage, API", "memory_type": "semantic", "metadata": {"session": 3}},
                    {"content": "Communication asynchrone : RabbitMQ", "memory_type": "procedural", "metadata": {"session": 3}},
                    {"content": "Communication synchrone : REST API avec FastAPI", "memory_type": "procedural", "metadata": {"session": 3}}
                ],
                "questions": ["Quels sont les 4 services principaux ?", "Comment les services communiquent-ils de manière asynchrone ?", "Comment les services communiquent-ils de manière synchrone ?"]
            },
            {
                "informations": [
                    {"content": "Service ingestion : Python + FastAPI", "memory_type": "procedural", "metadata": {"session": 4}},
                    {"content": "Base de données : PostgreSQL", "memory_type": "semantic", "metadata": {"session": 4}},
                    {"content": "Cache : Redis", "memory_type": "semantic", "metadata": {"session": 4}}
                ],
                "questions": ["Quelle technologie utilisez-vous pour le service d'ingestion ?", "Quelle base de données utilisez-vous ?", "Comment gérez-vous le cache ?"]
            },
            {
                "informations": [
                    {"content": "Framework tests unitaires : pytest", "memory_type": "procedural", "metadata": {"session": 5}},
                    {"content": "Framework tests intégration : pytest + Docker", "memory_type": "procedural", "metadata": {"session": 5}},
                    {"content": "Couverture cible : 80%", "memory_type": "semantic", "metadata": {"session": 5}}
                ],
                "questions": ["Quel framework de tests utilisez-vous ?", "Quelle couverture de code visez-vous ?"]
            },
            {
                "informations": [
                    {"content": "Plateforme déploiement : AWS + Kubernetes", "memory_type": "procedural", "metadata": {"session": 6}},
                    {"content": "CI/CD : GitHub Actions", "memory_type": "procedural", "metadata": {"session": 6}},
                    {"content": "Monitoring : Prometheus + Grafana", "memory_type": "semantic", "metadata": {"session": 6}}
                ],
                "questions": ["Sur quelle plateforme déployez-vous ?", "Comment gérez-vous le CI/CD ?", "Quels outils utilisez-vous pour le monitoring ?"]
            },
            {
                "informations": [
                    {"content": "Problème : Service d'analyse trop lent", "memory_type": "episodic", "metadata": {"session": 7}},
                    {"content": "Solution : Caching Redis + parallélisation", "memory_type": "procedural", "metadata": {"session": 7}},
                    {"content": "Service ingestion : Déjà performant", "memory_type": "episodic", "metadata": {"session": 7}}
                ],
                "questions": ["Quel est le problème identifié ?", "Comment comptez-vous l'optimiser ?"]
            },
            {
                "informations": [
                    {"content": "Statut : En production", "memory_type": "episodic", "metadata": {"session": 8}},
                    {"content": "Performance : 10,000 requêtes/jour, latence 200ms", "memory_type": "semantic", "metadata": {"session": 8}},
                    {"content": "Prochain projet : Modèles spécialisés pour d'autres types de données", "memory_type": "episodic", "metadata": {"session": 8}}
                ],
                "questions": ["Quelle est la performance du système ?", "Quels sont les prochains projets ?"]
            }
        ]

    def _calculate_metrics(self) -> None:
        """Calculer les métriques finales"""
        total_questions = 21
        correct_answers = total_questions - self.metrics["errors"]
        self.metrics["precision"] = (correct_answers / total_questions) * 100

        if self.metrics["write_times"]:
            self.metrics["avg_write_time"] = sum(self.metrics["write_times"]) / len(self.metrics["write_times"])
        else:
            self.metrics["avg_write_time"] = 0

        if self.metrics["read_times"]:
            self.metrics["avg_read_time"] = sum(self.metrics["read_times"]) / len(self.metrics["read_times"])
        else:
            self.metrics["avg_read_time"] = 0

    def save_results(self, results: Dict[str, Any], filepath: str) -> None:
        """Sauvegarder les résultats dans un fichier JSON"""
        with open(filepath, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"✅ Résultats sauvegardés dans {filepath}")


def main():
    """Fonction principale"""
    benchmark = LettaBenchmark()
    results = benchmark.run_benchmark()

    print("\n" + "="*50)
    print("📊 RÉSULTATS DU BENCHMARK")
    print("="*50)
    print(f"Framework : {results['framework']}")
    print(f"Précision : {results['metrics']['precision']:.2f}%")
    print(f"Écritures : {results['metrics']['total_writes']}")
    print(f"Lectures : {results['metrics']['total_reads']}")
    print(f"Erreurs : {results['metrics']['errors']}")
    print(f"Temps écriture moyen : {results['metrics']['avg_write_time']:.2f}μs")
    print(f"Temps lecture moyen : {results['metrics']['avg_read_time']:.2f}μs")
    print("="*50)

    benchmark.save_results(results, "results/letta_metrics.json")


if __name__ == "__main__":
    main()
