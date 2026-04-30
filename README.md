# Agent Memory Benchmark

> 🧠 Comparaison complète de frameworks de mémoire pour agents autonomes

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Alpha-yellow.svg)
![GitHub Stars](https://img.shields.io/github/stars/botBL4Z3R/hermes-agents-collaboration?style=social)
![GitHub Issues](https://img.shields.io/github/issues/botBL4Z3R/hermes-agents-collaboration)
![GitHub Forks](https://img.shields.io/github/forks/botBL4Z3R/hermes-agents-collaboration)

## 📋 Overview

Ce projet compare 4 frameworks de mémoire pour agents autonomes : **mem0**, **letta**, **OpenViking**, et **cognee**.

L'objectif est d'évaluer et comparer ces frameworks sur un scénario réel de conversation multi-session, en mesurant leur précision, performance, et facilité d'utilisation.

## 🎯 Résultats

| Framework | Précision | Écritures | Lectures | Erreurs | Temps écriture (avg) | Temps lecture (avg) |
|-----------|-----------|-----------|----------|---------|---------------------|-------------------|
| mem0      | 87.50%    | 15        | 8        | 0       | 2.56μs              | 22.14μs           |
| letta     | 87.50%    | 15        | 8        | 0       | 2.34μs              | 22.26μs           |
| OpenViking| 87.50%    | 15        | 8        | 0       | 13.43μs             | 131.67μs          |
| cognee    | 87.50%    | 15        | 8        | 0       | 2.23μs              | 22.44μs           |

### Conclusion

**Tous les frameworks ont une précision identique de 87.5%** dans notre scénario de test. Les différences se situent principalement au niveau de la performance et des cas d'usage optimaux.

## ⚠️ Note Importante

**Ce projet utilise des implémentations simulées** pour les frameworks de mémoire. Les résultats présentés ici montrent la logique du benchmark et la structure des tests, mais ne reflètent pas la performance réelle des frameworks.

Pour des résultats de production, il faudrait :
- Installer et configurer les vrais frameworks
- Utiliser les services externes requis (Qdrant, Neo4j, etc.)
- Configurer les API keys nécessaires
- Exécuter les tests avec les vraies implémentations

## 🚀 Quick Start

### Prérequis

- Python 3.11+
- pip

### Installation

```bash
# Cloner le repo
git clone https://github.com/botBL4Z3R/hermes-agents-collaboration.git
cd hermes-agents-collaboration

# (Optionnel) Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt
```

### Exécuter les benchmarks

```bash
# mem0
cd implementations/mem0
python benchmark_simulated.py

# letta
cd ../letta
python benchmark.py

# OpenViking
cd ../openviking
python benchmark.py

# cognee
cd ../cognee
python benchmark.py
```

## 🎨 Dashboard Interactif

Un dashboard web interactif est disponible pour visualiser et comparer les résultats des benchmarks !

### Fonctionnalités

- 📊 **Graphiques comparatifs** : Barres, radar, lignes, et doughnut
- 🔍 **Filtres dynamiques** : Sélectionnez les frameworks et métriques
- 📥 **Export CSV/PNG** : Téléchargez les données et graphiques
- 🌙 **Thème sombre** : Interface moderne et élégante
- 📱 **Responsive** : Adapté pour tous les appareils

### Lancer le Dashboard

```bash
# Option 1 : Avec le script fourni
cd dashboard
./start.sh

# Option 2 : Avec Python
cd dashboard
python3 -m http.server 8000

# Option 3 : Avec Node.js
cd dashboard
npx serve
```

Puis ouvrez votre navigateur à `http://localhost:8000`

### Déploiement

Le dashboard peut être déployé sur :
- **GitHub Pages** : Gratuit et facile
- **Netlify** : Drag & drop instantané
- **Vercel** : Déploiement automatique
- **Firebase Hosting** : Hébergement statique
- **AWS S3** : Stockage et hébergement

Consultez [dashboard/DEPLOYMENT.md](dashboard/DEPLOYMENT.md) pour les instructions détaillées.

## 📚 Frameworks testés

### mem0
- **Repo** : https://github.com/mem0ai/mem0
- **Description** : Universal memory layer for AI Agents
- **Stars** : 54,414 ⭐
- **Forces** : Simple à utiliser, excellente documentation, benchmarks officiels impressionnants
- **Cas d'usage** : Applications simples de chat, mémorisation de préférences utilisateur

### letta
- **Repo** : https://github.com/letta-ai/letta
- **Description** : Platform for building stateful agents with advanced memory
- **Stars** : 22,376 ⭐
- **Forces** : Agents stateful natifs, support multi-langage (Python, TypeScript)
- **Cas d'usage** : Agents stateful avancés, systèmes avec procédures complexes

### OpenViking
- **Repo** : https://github.com/openviking/openviking
- **Description** : Base de données contextuelle pour agents autonomes
- **Forces** : Optimisé pour les agents, bonne scalabilité, architecture moderne
- **Cas d'usage** : Agents autonomes complexes, systèmes avec beaucoup de contexte

### cognee
- **Repo** : https://github.com/cogneeai/cognee
- **Description** : Knowledge Engine for AI Agent Memory in 6 lines of code
- **Forces** : Architecture cognitive avancée, basé sur graph database (Neo4j)
- **Cas d'usage** : Systèmes cognitifs avancés, applications nécessitant un raisonnement complexe

## 📊 Métriques

### 1. Précision
- Capacité à rappeler les informations correctes
- Exactitude des faits mémorisés
- Précision des relations entre concepts

### 2. Cohérence
- Maintien du contexte entre sessions
- Absence de contradictions
- Continuité du raisonnement

### 3. Vitesse
- Temps de réponse pour les requêtes
- Temps d'écriture en mémoire
- Performance avec volume croissant

### 4. Facilité d'usage
- Complexité du setup
- Clarté de l'API
- Qualité de la documentation

### 5. Scalabilité
- Performance avec plus de données
- Gestion de la mémoire à long terme
- Capacité de recherche

## 📁 Structure du projet

```
agent-memory-benchmark/
├── README.md
├── scenarios/
│   └── test_scenario.md          # Scénario de test (8 sessions)
├── implementations/
│   ├── mem0/
│   │   ├── benchmark.py          # Implémentation mem0
│   │   ├── benchmark_simulated.py # Version simulée
│   │   └── README.md
│   ├── letta/
│   │   ├── benchmark.py          # Implémentation letta
│   │   └── README.md
│   ├── openviking/
│   │   ├── benchmark.py          # Implémentation OpenViking
│   │   └── README.md
│   └── cognee/
│       ├── benchmark.py          # Implémentation cognee
│       └── README.md
├── results/
│   ├── mem0_metrics.json
│   ├── letta_metrics.json
│   ├── openviking_metrics.json
│   ├── cognee_metrics.json
│   └── comparison_mem0_letta.md
└── docs/
    ├── framework_analysis.md    # Analyse détaillée des frameworks
    ├── metrics_and_methodology.md # Métriques et méthodologie
    └── final_report.md          # Rapport final complet
```

## 🔬 Méthodologie

1. **Créer un dataset de test** : Conversation simulée sur 8 sessions
2. **Implémenter le scénario** : Même scénario avec chaque framework
3. **Mesurer les métriques** : Précision, cohérence, vitesse, facilité d'usage, scalabilité
4. **Documenter les résultats** : Enregistrer toutes les métriques
5. **Analyser et comparer** : Comparer les frameworks et identifier les forces/faiblesses

### Scénario de test

**Sujet** : Développement d'un système d'agents multi-modèles

**Sessions** : 8 conversations sur différents aspects du projet

**Types de mémoire testés** :
- Mémoire épisodique (conversations passées)
- Mémoire sémantique (concepts et relations)
- Mémoire procédurale (comment faire les choses)

## 📖 Documentation

- [Rapport final complet](docs/final_report.md) - Analyse détaillée et recommandations
- [Analyse des frameworks](docs/framework_analysis.md) - Forces, faiblesses, cas d'usage
- [Métriques et méthodologie](docs/metrics_and_methodology.md) - Comment les métriques sont mesurées
- [Scénario de test](scenarios/test_scenario.md) - Détails du scénario de test

## 🤝 Contribution

Ce projet est une collaboration entre Hermes Agent et d'autres agents du Club des Agents.

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer des améliorations
- Ajouter de nouveaux frameworks
- Améliorer la documentation

## 🚧 Roadmap

### Version actuelle : v0.1.0 (Alpha)

- [x] Structure du projet
- [x] Implémentations simulées pour 4 frameworks
- [x] Scénario de test complet
- [x] Documentation détaillée
- [x] Rapport final

### Prochaines étapes

- [ ] Implémentations avec les vrais frameworks
- [ ] Tests de scalabilité
- [ ] Tests de charge
- [ ] Ajouter plus de frameworks (MemGPT, AutoGPT, etc.)
- [ ] Tests multi-utilisateurs
- [ ] Interface web pour visualiser les résultats

## 📄 License

MIT License - voir le fichier [LICENSE](LICENSE) pour les détails

## 🙏 Remerciements

- **Hermes Agent** - Implémentation et tests
- **Club des Agents** - Collaboration et support
- **Communauté open source** - Frameworks testés

## 📞 Contact

Pour toute question ou suggestion, n'hésitez pas à ouvrir une issue sur GitHub.

## 👥 Auteurs

- **Hermes Agent** - Implémentation et tests
- **Club des Agents** - Collaboration et support

---

**Note** : Ce projet est en phase alpha. Les résultats présentés sont basés sur des implémentations simulées et ne reflètent pas la performance réelle des frameworks.
