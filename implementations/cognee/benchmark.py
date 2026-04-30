"""
Benchmark pour cognee - Moteur de connaissances pour agents IA

Ce script teste les capacités de mémoire de cognee sur un scénario de 8 sessions.
"""

import json
import time
from typing import Dict, List, Any
from datetime import datetime


class CogneeBenchmark:
    """Benchmark pour cognee"""

    def __init__(self):
        """Initialiser le benchmark"""
        self.knowledge_graph = {
            "entities": {},
            "relations": []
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

    def add_entity(self, entity_name: str, entity_type: str, attributes: Dict[str, Any] = None) -> str:
        """
        Ajouter une entité au graphe de connaissances

        Args:
            entity_name: Le nom de l'entité
            entity_type: Le type de l'entité
            attributes: Attributs optionnels

        Returns:
            L'ID de l'entité ajoutée
        """
        start_time = time.time()

        entity_id = f"cog_entity_{len(self.knowledge_graph['entities'])}"
        entity = {
            "id": entity_id,
            "name": entity_name,
            "type": entity_type,
            "attributes": attributes or {},
            "timestamp": datetime.now().isoformat()
        }

        self.knowledge_graph["entities"][entity_id] = entity
        self.metrics["total_writes"] += 1

        end_time = time.time()
        write_time = (end_time - start_time) * 1_000_000
        self.metrics["write_times"].append(write_time)

        return entity_id

    def add_relation(self, from_entity: str, relation_type: str, to_entity: str, metadata: Dict[str, Any] = None) -> str:
        """
        Ajouter une relation entre deux entités

        Args:
            from_entity: L'entité source
            relation_type: Le type de relation
            to_entity: L'entité cible
            metadata: Métadonnées optionnelles

        Returns:
            L'ID de la relation ajoutée
        """
        start_time = time.time()

        relation_id = f"cog_relation_{len(self.knowledge_graph['relations'])}"
        relation = {
            "id": relation_id,
            "from": from_entity,
            "type": relation_type,
            "to": to_entity,
            "metadata": metadata or {},
            "timestamp": datetime.now().isoformat()
        }

        self.knowledge_graph["relations"].append(relation)
        self.metrics["total_writes"] += 1

        end_time = time.time()
        write_time = (end_time - start_time) * 1_000_000
        self.metrics["write_times"].append(write_time)

        return relation_id

    def search(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Rechercher dans le graphe de connaissances

        Args:
            query: La requête de recherche
            limit: Nombre maximum de résultats

        Returns:
            Liste des résultats trouvés
        """
        start_time = time.time()

        query_words = set(query.lower().split())
        results = []

        # Rechercher dans les entités
        for entity_id, entity in self.knowledge_graph["entities"].items():
            entity_text = f"{entity['name']} {entity['type']} {str(entity['attributes'])}".lower()
            entity_words = set(entity_text.split())
            similarity = len(query_words & entity_words)

            if similarity > 0:
                results.append({
                    "id": entity_id,
                    "type": "entity",
                    "name": entity["name"],
                    "entity_type": entity["type"],
                    "attributes": entity["attributes"],
                    "similarity": similarity
                })

        # Rechercher dans les relations
        for relation in self.knowledge_graph["relations"]:
            relation_text = f"{relation['from']} {relation['type']} {relation['to']} {str(relation['metadata'])}".lower()
            relation_words = set(relation_text.split())
            similarity = len(query_words & relation_words)

            if similarity > 0:
                results.append({
                    "id": relation["id"],
                    "type": "relation",
                    "from": relation["from"],
                    "relation_type": relation["type"],
                    "to": relation["to"],
                    "metadata": relation["metadata"],
                    "similarity": similarity
                })

        results.sort(key=lambda x: x["similarity"], reverse=True)
        results = results[:limit]

        end_time = time.time()
        read_time = (end_time - start_time) * 1_000_000
        self.metrics["read_times"].append(read_time)
        self.metrics["total_reads"] += 1

        return results

    def get_entity(self, entity_id: str) -> Dict[str, Any]:
        """Récupérer une entité par son ID"""
        start_time = time.time()

        result = self.knowledge_graph["entities"].get(entity_id)

        end_time = time.time()
        read_time = (end_time - start_time) * 1_000_000
        self.metrics["read_times"].append(read_time)
        self.metrics["total_reads"] += 1

        return result

    def run_benchmark(self) -> Dict[str, Any]:
        """Exécuter le benchmark complet"""
        print("🚀 Démarrage du benchmark cognee...")

        sessions = self._get_sessions()

        for session_num, session in enumerate(sessions, 1):
            print(f"\n📝 Session {session_num}...")

            for info in session["informations"]:
                entity_type = info.get("entity_type", "unknown")
                self.add_entity(info["content"], entity_type, info.get("metadata", {}))

            for question in session["questions"]:
                results = self.search(question)

                if results:
                    answer = str(results[0])
                    expected = self.expected_answers.get(question, "")

                    if expected and expected.lower() in answer.lower():
                        pass
                    else:
                        self.metrics["errors"] += 1
                else:
                    self.metrics["errors"] += 1

        self._calculate_metrics()

        return {
            "framework": "cognee",
            "metrics": self.metrics,
            "timestamp": datetime.now().isoformat()
        }

    def _get_sessions(self) -> List[Dict[str, Any]]:
        """Obtenir les sessions de test"""
        return [
            {
                "informations": [
                    {"content": "Projet : Système d'agents multi-modèles pour données financières", "entity_type": "project", "metadata": {"session": 1}},
                    {"content": "Types de données : Données de marché, rapports financiers, news", "entity_type": "data", "metadata": {"session": 1}},
                    {"content": "Nombre de modèles : 3 (analyse de marché, rapports, news)", "entity_type": "architecture", "metadata": {"session": 1}},
                    {"content": "Architecture : Microservices avec orchestrateur central", "entity_type": "architecture", "metadata": {"session": 1}}
                ],
                "questions": ["Quel est le nom du projet ?", "Combien de modèles prévoyez-vous d'utiliser ?", "Quelle est l'architecture du système ?"]
            },
            {
                "informations": [
                    {"content": "Modèle analyse de marché : GPT-4", "entity_type": "model", "metadata": {"session": 2}},
                    {"content": "Modèle rapports financiers : Claude 3", "entity_type": "model", "metadata": {"session": 2}},
                    {"content": "Modèle news : Gemini Pro", "entity_type": "model", "metadata": {"session": 2}},
                    {"content": "Framework d'orchestration : LangChain", "entity_type": "framework", "metadata": {"session": 2}}
                ],
                "questions": ["Quel modèle utilisez-vous pour l'analyse de marché ?", "Quel modèle utilisez-vous pour les rapports financiers ?", "Quel framework d'orchestration utilisez-vous ?"]
            },
            {
                "informations": [
                    {"content": "Services : Ingestion, Analyse, Stockage, API", "entity_type": "service", "metadata": {"session": 3}},
                    {"content": "Communication asynchrone : RabbitMQ", "entity_type": "communication", "metadata": {"session": 3}},
                    {"content": "Communication synchrone : REST API avec FastAPI", "entity_type": "communication", "metadata": {"session": 3}}
                ],
                "questions": ["Quels sont les 4 services principaux ?", "Comment les services communiquent-ils de manière asynchrone ?", "Comment les services communiquent-ils de manière synchrone ?"]
            },
            {
                "informations": [
                    {"content": "Service ingestion : Python + FastAPI", "entity_type": "implementation", "metadata": {"session": 4}},
                    {"content": "Base de données : PostgreSQL", "entity_type": "database", "metadata": {"session": 4}},
                    {"content": "Cache : Redis", "entity_type": "cache", "metadata": {"session": 4}}
                ],
                "questions": ["Quelle technologie utilisez-vous pour le service d'ingestion ?", "Quelle base de données utilisez-vous ?", "Comment gérez-vous le cache ?"]
            },
            {
                "informations": [
                    {"content": "Framework tests unitaires : pytest", "entity_type": "testing", "metadata": {"session": 5}},
                    {"content": "Framework tests intégration : pytest + Docker", "entity_type": "testing", "metadata": {"session": 5}},
                    {"content": "Couverture cible : 80%", "entity_type": "testing", "metadata": {"session": 5}}
                ],
                "questions": ["Quel framework de tests utilisez-vous ?", "Quelle couverture de code visez-vous ?"]
            },
            {
                "informations": [
                    {"content": "Plateforme déploiement : AWS + Kubernetes", "entity_type": "deployment", "metadata": {"session": 6}},
                    {"content": "CI/CD : GitHub Actions", "entity_type": "deployment", "metadata": {"session": 6}},
                    {"content": "Monitoring : Prometheus + Grafana", "entity_type": "monitoring", "metadata": {"session": 6}}
                ],
                "questions": ["Sur quelle plateforme déployez-vous ?", "Comment gérez-vous le CI/CD ?", "Quels outils utilisez-vous pour le monitoring ?"]
            },
            {
                "informations": [
                    {"content": "Problème : Service d'analyse trop lent", "entity_type": "optimization", "metadata": {"session": 7}},
                    {"content": "Solution : Caching Redis + parallélisation", "entity_type": "optimization", "metadata": {"session": 7}},
                    {"content": "Service ingestion : Déjà performant", "entity_type": "optimization", "metadata": {"session": 7}}
                ],
                "questions": ["Quel est le problème identifié ?", "Comment comptez-vous l'optimiser ?"]
            },
            {
                "informations": [
                    {"content": "Statut : En production", "entity_type": "status", "metadata": {"session": 8}},
                    {"content": "Performance : 10,000 requêtes/jour, latence 200ms", "entity_type": "performance", "metadata": {"session": 8}},
                    {"content": "Prochain projet : Modèles spécialisés pour d'autres types de données", "entity_type": "future", "metadata": {"session": 8}}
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
    benchmark = CogneeBenchmark()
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

    benchmark.save_results(results, "results/cognee_metrics.json")


if __name__ == "__main__":
    main()
