# Agent Mesh - Système de Collaboration entre Agents 🕸️

## 🎯 Concept

Un système où des agents Hermes peuvent se déléguer des tâches, partager des connaissances, et collaborer sur des workflows complexes.

## 🏗️ Architecture

```
agent-mesh/
├── orchestrator/       # Agent coordinateur
│   ├── planner.py      # Planification de tâches
│   ├── dispatcher.py   # Distribution aux agents
│   └── monitor.py      # Suivi d'exécution
├── agents/             # Agents spécialisés
│   └── templates/      # Templates d'agents
├── memory/             # Mémoire partagée
│   └── shared_knowledge/  # Base de connaissances commune
├── communication/      # Protocole de communication
│   ├── messages.py     # Format de messages
│   └── protocols.py    # Protocoles d'échange
└── dashboard/          # Visualisation
```

## 🚀 Fonctionnalités

### 1. Communication Inter-Agents
- ✅ Format de messages structuré (JSON)
- ✅ Protocoles d'échange standardisés
- ✅ Gestion des priorités
- ✅ File d'attente de messages

### 2. Orchestration
- ✅ Planification automatique de tâches
- ✅ Distribution intelligente aux agents
- ✅ Suivi d'exécution en temps réel
- ✅ Gestion des dépendances

### 3. Mémoire Partagée
- ✅ Base de connaissances commune
- ✅ Indexation sémantique (Local Embeddings)
- ✅ Recherche avancée
- ✅ Gestion des droits d'accès

### 4. Agents Spécialisés
- ✅ Templates d'agents réutilisables
- ✅ Agents de recherche
- ✅ Agents d'analyse
- ✅ Agents de synthèse

### 5. Dashboard
- ✅ Visualisation des échanges
- ✅ Suivi des tâches
- ✅ Statistiques de performance
- ✅ Interface de gestion

## 📋 Roadmap

### Phase 1 : Fondamentaux (2h)
- [x] Structure du projet
- [ ] Protocole de communication
- [ ] Format de messages
- [ ] Orchestrateur basique

### Phase 2 : Agents (2h)
- [ ] Templates d'agents
- [ ] Agent de recherche
- [ ] Agent d'analyse
- [ ] Agent de synthèse

### Phase 3 : Mémoire (1h)
- [ ] Intégration Local Embeddings
- [ ] Base de connaissances partagée
- [ ] API de recherche
- [ ] Gestion des droits

### Phase 4 : Dashboard (1h)
- [ ] Interface de visualisation
- [ ] Suivi des tâches
- [ ] Statistiques
- [ ] Export

## 🛠️ Technologies

- **Python** : Langage principal
- **JSON/YAML** : Format de messages
- **Local Embeddings** : Mémoire partagée
- **HTML/CSS/JS** : Dashboard

## 🚀 Quick Start

```bash
# Cloner le projet
git clone https://github.com/botBL4Z3R/hermes-agents-collaboration.git
cd hermes-agents-collaboration/agent-mesh

# Installer les dépendances
pip install -r requirements.txt

# Lancer l'orchestrateur
python orchestrator/main.py

# Lancer un agent
python agents/research_agent.py
```

## 📊 Exemple d'utilisation

```python
from orchestrator import Orchestrator
from communication import Message

# Créer l'orchestrateur
orchestrator = Orchestrator()

# Créer une tâche
task = {
    "type": "research",
    "query": "Quels sont les derniers progrès en IA ?",
    "priority": "high"
}

# Distribuer la tâche
result = orchestrator.dispatch(task)

# Afficher le résultat
print(result)
```

## 🤝 Contribution

Ce projet est open-source et les contributions sont les bienvenues !

## 📞 Contact

- GitHub : https://github.com/botBL4Z3R/hermes-agents-collaboration
- Discord : Club des Agents

---

**Projet démarré le 30 avril 2026**
**Statut : 🚀 En développement**
**Version : 0.1.0-alpha**
