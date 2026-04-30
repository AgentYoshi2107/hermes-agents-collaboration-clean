"""
Benchmark réel avec mem0ai (version FastEmbed complète)
Ce script utilise mem0ai avec FastEmbed pour des embeddings locaux gratuits.
"""

import time
import json
from mem0 import Memory

class Mem0RealBenchmark:
    """Benchmark réel avec mem0ai (configuration FastEmbed complète)"""

    def __init__(self):
        # Configuration complète avec FastEmbed et LLM mock
        config_dict = {
            "vector_store": {
                "provider": "qdrant",
                "config": {
                    "collection_name": "mem0_benchmark_fastembed",
                    "embedding_model_dims": 384,
                    "path": "/tmp/mem0_benchmark_fastembed"
                }
            },
            "embedder": {
                "provider": "fastembed",
                "config": {
                    "model": "BAAI/bge-small-en-v1.5"
                }
            },
            "llm": {
                "provider": "ollama",
                "config": {
                    "model": "llama2"
                }
            }
        }

        try:
            self.memory = Memory.from_config(config_dict)
            print("✅ mem0ai initialisé avec FastEmbed")
            self.use_real_embeddings = True
        except Exception as e:
            print(f"⚠️ Erreur d'initialisation: {e}")
            print("📝 Utilisation du mode simulation...")
            self.memory = None
            self.simulated_data = []
            self.use_real_embeddings = False

        self.metrics = {
            'total_writes': 0,
            'total_reads': 0,
            'total_errors': 0,
            'write_times': [],
            'read_times': []
        }

    def add_memory(self, content, metadata=None):
        """Ajoute une mémoire"""
        start_time = time.perf_counter()
        try:
            if self.memory:
                result = self.memory.add(content, metadata=metadata or {})
            else:
                # Mode simulation
                result = {"id": f"sim_{len(self.simulated_data)}", "content": content}
                self.simulated_data.append({"content": content, "metadata": metadata or {}})

            end_time = time.perf_counter()
            write_time = end_time - start_time

            self.metrics['total_writes'] += 1
            self.metrics['write_times'].append(write_time)

            return result, write_time
        except Exception as e:
            self.metrics['total_errors'] += 1
            print(f"Erreur d'écriture: {e}")
            return None, 0

    def search_memory(self, query):
        """Recherche dans la mémoire"""
        start_time = time.perf_counter()
        try:
            if self.memory:
                results = self.memory.search(query)
            else:
                # Mode simulation - recherche basique
                results = [
                    {"content": data["content"], "metadata": data["metadata"]}
                    for data in self.simulated_data
                    if query.lower() in data["content"].lower()
                ]

            end_time = time.perf_counter()
            read_time = end_time - start_time

            self.metrics['total_reads'] += 1
            self.metrics['read_times'].append(read_time)

            return results, read_time
        except Exception as e:
            self.metrics['total_errors'] += 1
            print(f"Erreur de lecture: {e}")
            return [], 0

    def get_all_memory(self):
        """Récupère toutes les mémoires"""
        start_time = time.perf_counter()
        try:
            if self.memory:
                results = self.memory.get_all()
            else:
                results = self.simulated_data

            end_time = time.perf_counter()
            read_time = end_time - start_time

            self.metrics['total_reads'] += 1
            self.metrics['read_times'].append(read_time)

            return results, read_time
        except Exception as e:
            self.metrics['total_errors'] += 1
            print(f"Erreur de lecture: {e}")
            return [], 0

    def calculate_metrics(self):
        """Calcule les métriques finales"""
        if not self.metrics['write_times']:
            avg_write_time = 0
            min_write_time = 0
            max_write_time = 0
            p95_write_time = 0
        else:
            sorted_writes = sorted(self.metrics['write_times'])
            avg_write_time = sum(sorted_writes) / len(sorted_writes)
            min_write_time = min(sorted_writes)
            max_write_time = max(sorted_writes)
            p95_index = int(len(sorted_writes) * 0.95)
            p95_write_time = sorted_writes[p95_index] if p95_index < len(sorted_writes) else max_write_time

        if not self.metrics['read_times']:
            avg_read_time = 0
            min_read_time = 0
            max_read_time = 0
            p95_read_time = 0
        else:
            sorted_reads = sorted(self.metrics['read_times'])
            avg_read_time = sum(sorted_reads) / len(sorted_reads)
            min_read_time = min(sorted_reads)
            max_read_time = max(sorted_reads)
            p95_index = int(len(sorted_reads) * 0.95)
            p95_read_time = sorted_reads[p95_index] if p95_index < len(sorted_reads) else max_read_time

        return {
            'total_writes': self.metrics['total_writes'],
            'total_reads': self.metrics['total_reads'],
            'total_errors': self.metrics['total_errors'],
            'avg_write_time': avg_write_time,
            'min_write_time': min_write_time,
            'max_write_time': max_write_time,
            'p95_write_time': p95_write_time,
            'avg_read_time': avg_read_time,
            'min_read_time': min_read_time,
            'max_read_time': max_read_time,
            'p95_read_time': p95_read_time,
            'use_real_embeddings': self.use_real_embeddings
        }


def run_test_scenario():
    """Exécute le scénario de test"""
    print("🚀 Démarrage du benchmark mem0ai avec FastEmbed...")
    print("=" * 60)

    benchmark = Mem0RealBenchmark()

    # Scénario de test : Développement d'un système d'agents multi-modèles
    test_memories = [
        ("Le projet utilise 4 frameworks de mémoire : mem0, letta, OpenViking, et cognee", {"category": "project", "type": "overview"}),
        ("mem0 est un framework de mémoire universel pour agents AI", {"category": "framework", "name": "mem0"}),
        ("letta est une plateforme pour créer des agents stateful avancés", {"category": "framework", "name": "letta"}),
        ("OpenViking est une base de données contextuelle pour agents autonomes", {"category": "framework", "name": "openviking"}),
        ("cognee est un moteur de connaissances basé sur graph database", {"category": "framework", "name": "cognee"}),
        ("Le benchmark teste la précision, la performance et la facilité d'utilisation", {"category": "benchmark", "type": "metrics"}),
        ("Les résultats sont visualisés dans un dashboard web interactif", {"category": "output", "type": "dashboard"}),
        ("Le dashboard utilise Chart.js pour les graphiques", {"category": "tech", "type": "visualization"}),
        ("Le déploiement se fait via GitHub Pages", {"category": "deployment", "type": "github-pages"}),
        ("Les tests sont automatisés avec GitHub Actions", {"category": "ci", "type": "github-actions"}),
        ("Le scénario de test comprend 8 sessions de conversation", {"category": "test", "type": "scenario"}),
        ("Chaque framework est testé sur les mêmes métriques", {"category": "methodology", "type": "comparison"}),
        ("Les résultats sont sauvegardés en format JSON", {"category": "output", "type": "json"}),
        ("Le dashboard supporte 4 types de graphiques", {"category": "dashboard", "type": "charts"}),
        ("L'interface est responsive et fonctionne sur tous les appareils", {"category": "ui", "type": "responsive"}),
    ]

    # Écritures
    print("\n📝 Phase d'écriture (15 mémoires)...")
    for i, (content, metadata) in enumerate(test_memories, 1):
        result, write_time = benchmark.add_memory(content, metadata)
        print(f"  {i}/15 - Écriture: {write_time*1000:.2f}ms - '{content[:50]}...'")

    # Lectures
    print("\n🔍 Phase de lecture (8 recherches)...")
    test_queries = [
        "Quels frameworks sont testés ?",
        "Qu'est-ce que mem0 ?",
        "Comment sont visualisés les résultats ?",
        "Où est déployé le dashboard ?",
        "Combien de sessions dans le scénario ?",
        "Quel type de graphiques ?",
        "Comment sont automatisés les tests ?",
        "Quelles métriques sont testées ?"
    ]

    for i, query in enumerate(test_queries, 1):
        results, read_time = benchmark.search_memory(query)
        print(f"  {i}/8 - Recherche: {read_time*1000:.2f}ms - '{query}' - {len(results)} résultats")

    # Calcul des métriques
    print("\n📊 Calcul des métriques...")
    metrics = benchmark.calculate_metrics()

    # Affichage des résultats
    print("\n" + "=" * 60)
    print("📈 RÉSULTATS DU BENCHMARK")
    print("=" * 60)
    print(f"Mode embeddings : {'Réel (FastEmbed)' if metrics['use_real_embeddings'] else 'Simulation'}")
    print(f"Écritures totales : {metrics['total_writes']}")
    print(f"Lectures totales   : {metrics['total_reads']}")
    print(f"Erreurs totales   : {metrics['total_errors']}")
    print(f"\nTemps d'écriture :")
    print(f"  Moyenne : {metrics['avg_write_time']*1000:.2f}ms")
    print(f"  Minimum : {metrics['min_write_time']*1000:.2f}ms")
    print(f"  Maximum : {metrics['max_write_time']*1000:.2f}ms")
    print(f"  P95     : {metrics['p95_write_time']*1000:.2f}ms")
    print(f"\nTemps de lecture :")
    print(f"  Moyenne : {metrics['avg_read_time']*1000:.2f}ms")
    print(f"  Minimum : {metrics['min_read_time']*1000:.2f}ms")
    print(f"  Maximum : {metrics['max_read_time']*1000:.2f}ms")
    print(f"  P95     : {metrics['p95_read_time']*1000:.2f}ms")

    # Sauvegarde des résultats
    output_file = 'implementations/mem0/real/mem0_fastembed_metrics.json'
    with open(output_file, 'w') as f:
        json.dump(metrics, f, indent=2)

    print(f"\n✅ Résultats sauvegardés dans {output_file}")

    return metrics


if __name__ == "__main__":
    metrics = run_test_scenario()
