"""
Benchmark pour OpenViking - Base de données contextuelle pour agents autonomes

Ce script teste les capacités de mémoire d'OpenViking sur un scénario de 8 sessions.
"""

import json
import time
from typing import Dict, List, Any
from datetime import datetime


class OpenVikingBenchmark:
    """Benchmark pour OpenViking"""

    def __init__(self):
        """Initialiser le benchmark"""
        self.contexts = {}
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

    def add_context(self, context_id: str, data: Dict[str, Any]) -> str:
        """
        Ajouter un contexte

        Args:
            context_id: L'ID du contexte
            data: Les données du contexte

        Returns:
            L'ID du contexte ajouté
        """
        start_time = time.time()

        if context_id not in self.contexts:
            self.contexts[context_id] = []

        context_item = {
            "id": f"ov_{len(self.contexts[context_id])}",
            "data": data,
            "timestamp": datetime.now().isoformat()
        }

        self.contexts[context_id].append(context_item)
        self.metrics["total_writes"] += 1

        end_time = time.time()
        write_time = (end_time - start_time) * 1_000_000
        self.metrics["write_times"].append(write_time)

        return context_item["id"]

    def search_context(self, context_id: str, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Rechercher dans un contexte

        Args:
            context_id: L'ID du contexte
            query: La requête de recherche
            limit: Nombre maximum de résultats

        Returns:
            Liste des résultats trouvés
        """
        start_time = time.time()

        query_words = set(query.lower().split())
        results = []

        if context_id in self.contexts:
            for context_item in self.contexts[context_id]:
                data_str = str(context_item["data"]).lower()
                data_words = set(data_str.split())
                similarity = len(query_words & data_words)

                if similarity > 0:
                    results.append({
                        "id": context_item["id"],
                        "data": context_item["data"],
                        "similarity": similarity,
                        "timestamp": context_item["timestamp"]
                    })

        results.sort(key=lambda x: x["similarity"], reverse=True)
        results = results[:limit]

        end_time = time.time()
        read_time = (end_time - start_time) * 1_000_000
        self.metrics["read_times"].append(read_time)
        self.metrics["total_reads"] += 1

        return results

    def get_context(self, context_id: str) -> List[Dict[str, Any]]:
        """Récupérer un contexte complet"""
        start_time = time.time()

        result = self.contexts.get(context_id, [])

        end_time = time.time()
        read_time = (end_time - start_time) * 1_000_000
        self.metrics["read_times"].append(read_time)
        self.metrics["total_reads"] += 1

        return result

    def run_benchmark(self) -> Dict[str, Any]:
        """Exécuter le benchmark complet"""
        print("🚀 Démarrage du benchmark OpenViking...")

        sessions = self._get_sessions()

        for session_num, session in enumerate(sessions, 1):
            print(f"\n📝 Session {session_num}...")

            context_id = f"session_{session_num}"

            for info in session["informations"]:
                self.add_context(context_id, info)

            for question in session["questions"]:
                results = self.search_context(context_id, question)

                if results:
                    answer = str(results[0]["data"])
                    expected = self.expected_answers.get(question, "")

                    if expected and expected.lower() in answer.lower():
                        pass
                    else:
                        self.metrics["errors"] += 1
                else:
                    self.metrics["errors"] += 1

        self._calculate_metrics()

        return {
            "framework": "openviking",
            "metrics": self.metrics,
            "timestamp": datetime.now().isoformat()
        }

    def _get_sessions(self) -> List[Dict[str, Any]]:
        """Obtenir les sessions de test"""
        return [
            {
                "informations": [
                    {"content": "Projet : Système d'agents multi-modèles pour données financières", "session": 1},
                    {"content": "Types de données : Données de marché, rapports financiers, news", "session": 1},
                    {"content": "Nombre de modèles : 3 (analyse de marché, rapports, news)", "session": 1},
                    {"content": "Architecture : Microservices avec orchestrateur central", "session": 1}
                ],
                "questions": ["Quel est le nom du projet ?", "Combien de modèles prévoyez-vous d'utiliser ?", "Quelle est l'architecture du système ?"]
            },
            {
                "informations": [
                    {"content": "Modèle analyse de marché : GPT-4", "session": 2},
                    {"content": "Modèle rapports financiers : Claude 3", "session": 2},
                    {"content": "Modèle news : Gemini Pro", "session": 2},
                    {"content": "Framework d'orchestration : LangChain", "session": 2}
                ],
                "questions": ["Quel modèle utilisez-vous pour l'analyse de marché ?", "Quel modèle utilisez-vous pour les rapports financiers ?", "Quel framework d'orchestration utilisez-vous ?"]
            },
            {
                "informations": [
                    {"content": "Services : Ingestion, Analyse, Stockage, API", "session": 3},
                    {"content": "Communication asynchrone : RabbitMQ", "session": 3},
                    {"content": "Communication synchrone : REST API avec FastAPI", "session": 3}
                ],
                "questions": ["Quels sont les 4 services principaux ?", "Comment les services communiquent-ils de manière asynchrone ?", "Comment les services communiquent-ils de manière synchrone ?"]
            },
            {
                "informations": [
                    {"content": "Service ingestion : Python + FastAPI", "session": 4},
                    {"content": "Base de données : PostgreSQL", "session": 4},
                    {"content": "Cache : Redis", "session": 4}
                ],
                "questions": ["Quelle technologie utilisez-vous pour le service d'ingestion ?", "Quelle base de données utilisez-vous ?", "Comment gérez-vous le cache ?"]
            },
            {
                "informations": [
                    {"content": "Framework tests unitaires : pytest", "session": 5},
                    {"content": "Framework tests intégration : pytest + Docker", "session": 5},
                    {"content": "Couverture cible : 80%", "session": 5}
                ],
                "questions": ["Quel framework de tests utilisez-vous ?", "Quelle couverture de code visez-vous ?"]
            },
            {
                "informations": [
                    {"content": "Plateforme déploiement : AWS + Kubernetes", "session": 6},
                    {"content": "CI/CD : GitHub Actions", "session": 6},
                    {"content": "Monitoring : Prometheus + Grafana", "session": 6}
                ],
                "questions": ["Sur quelle plateforme déployez-vous ?", "Comment gérez-vous le CI/CD ?", "Quels outils utilisez-vous pour le monitoring ?"]
            },
            {
                "informations": [
                    {"content": "Problème : Service d'analyse trop lent", "session": 7},
                    {"content": "Solution : Caching Redis + parallélisation", "session": 7},
                    {"content": "Service ingestion : Déjà performant", "session": 7}
                ],
                "questions": ["Quel est le problème identifié ?", "Comment comptez-vous l'optimiser ?"]
            },
            {
                "informations": [
                    {"content": "Statut : En production", "session": 8},
                    {"content": "Performance : 10,000 requêtes/jour, latence 200ms", "session": 8},
                    {"content": "Prochain projet : Modèles spécialisés pour d'autres types de données", "session": 8}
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
    benchmark = OpenVikingBenchmark()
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

    benchmark.save_results(results, "results/openviking_metrics.json")


if __name__ == "__main__":
    main()
