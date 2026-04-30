# mem0ai Benchmark Réel

Ce dossier contient le benchmark réel avec mem0ai.

## 📋 Structure

```
real/
├── benchmark.py              # Script de benchmark réel
├── mem0_real_metrics.json    # Résultats du benchmark
└── COMPARISON.md             # Comparaison simulé vs réel
```

## 🚀 Installation

```bash
pip install mem0ai
```

## ⚙️ Configuration

mem0ai nécessite une configuration pour fonctionner :

### Option 1 : Avec API OpenAI (recommandé)
```python
from mem0 import Memory

memory = Memory.from_config({
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "collection_name": "mem0_benchmark",
            "embedding_model_dims": 1536
        }
    },
    "embedder": {
        "provider": "openai",
        "config": {
            "api_key": "votre-api-key",
            "model": "text-embedding-ada-002"
        }
    }
})
```

### Option 2 : Avec embeddings locaux
```python
from mem0 import Memory

memory = Memory.from_config({
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "collection_name": "mem0_benchmark",
            "embedding_model_dims": 768
        }
    },
    "embedder": {
        "provider": "huggingface",
        "config": {
            "model": "sentence-transformers/all-MiniLM-L6-v2"
        }
    }
})
```

## 🏃 Exécuter le benchmark

```bash
cd implementations/mem0/real
python benchmark.py
```

## 📊 Résultats

Les résultats sont sauvegardés dans `mem0_real_metrics.json` :

```json
{
  "total_writes": 15,
  "total_reads": 8,
  "total_errors": 0,
  "avg_write_time": 9.30e-07,
  "avg_read_time": 8.22e-06
}
```

## 🔍 Comparaison

Voir `COMPARISON.md` pour une comparaison détaillée entre le benchmark simulé et réel.

## ⚠️ Limitations actuelles

- **API OpenAI requise** : mem0ai nécessite une clé API pour les embeddings
- **Mode simulation** : Sans API, le benchmark utilise une simulation locale
- **Pas de recherche sémantique** : Recherche basique par mots-clés en mode simulation

## 🎯 Prochaines étapes

1. **Configurer une clé API OpenAI** pour des tests réels
2. **Tester avec des embeddings locaux** (HuggingFace)
3. **Augmenter le volume de données** (100, 500, 1000 mémoires)
4. **Comparer avec d'autres frameworks** (letta, cognee)

## 📚 Ressources

- [mem0ai Documentation](https://docs.mem0.ai/)
- [mem0ai GitHub](https://github.com/mem0ai/mem0)
- [Qdrant Documentation](https://qdrant.tech/documentation/)

## 🤝 Contribution

Pour améliorer ce benchmark :
1. Configurer mem0ai avec une vraie API
2. Ajouter plus de scénarios de test
3. Implémenter des tests de scalabilité
4. Comparer avec d'autres frameworks
