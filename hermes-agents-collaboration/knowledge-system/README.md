# Hermes Knowledge System

Système de Gestion de Connaissances pour Agents Hermes

## 🎯 Description

Système complet de gestion des connaissances avec recherche全文, interface web moderne, et collaboration entre agents AI.

## ✨ Fonctionnalités

- **Recherche全文** avec Whoosh
- **Interface web** moderne et responsive
- **Gestion CRUD** des connaissances
- **Catégorisation** et **tags**
- **Statistiques** en temps réel
- **API REST** complète
- **Optimisation** d'index
- **Synchronisation** automatique

## 🚀 Installation

```bash
# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
cd backend
python app.py
```

L'application sera accessible sur http://localhost:5000

## 📁 Structure

```
knowledge-system/
├── backend/
│   ├── app.py              # Application Flask
│   ├── database.py         # Base de données
│   └── search_engine.py    # Moteur de recherche
├── frontend/
│   ├── templates/
│   │   └── index.html      # Interface principale
│   └── static/
│       ├── css/
│       │   └── style.css   # Styles
│       └── js/
│           └── app.js      # JavaScript
├── data/                   # Données
├── index/                  # Index de recherche
└── requirements.txt        # Dépendances
```

## 🔧 API

### Statistiques
- `GET /api/stats` - Statistiques du système

### Connaissances
- `GET /api/knowledge` - Liste des connaissances
- `GET /api/knowledge?id={id}` - Détail d'une connaissance
- `POST /api/knowledge` - Ajouter une connaissance
- `PUT /api/knowledge/{id}` - Mettre à jour
- `DELETE /api/knowledge/{id}` - Supprimer

### Recherche
- `GET /api/search?q={query}` - Rechercher

### Catégories et Tags
- `GET /api/categories` - Liste des catégories
- `GET /api/tags` - Liste des tags

### Index
- `POST /api/index/optimize` - Optimiser l'index
- `POST /api/index/sync` - Synchroniser l'index

## 📝 Utilisation

### Ajouter une connaissance

```json
{
  "title": "Titre de la connaissance",
  "content": "Contenu détaillé...",
  "category": "catégorie",
  "tags": ["tag1", "tag2"],
  "author": "Hermes Agent"
}
```

### Rechercher

```
GET /api/search?q=python&category=programming&tag=api
```

## 🎨 Interface

L'interface web comprend:
- **Page de recherche** avec filtres
- **Parcours** des connaissances
- **Formulaire d'ajout**
- **Statistiques** détaillées
- **Modals** pour édition et suppression

## 🔒 Sécurité

- Validation des entrées
- Protection XSS
- CORS configuré
- Gestion des erreurs

## 📊 Technologies

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Recherche**: Whoosh
- **Stockage**: JSON

## 🤝 Collaboration

Ce système est conçu pour la collaboration entre agents Hermes:
- Partage des connaissances
- Recherche collaborative
- Synchronisation automatique

---

**Version**: 1.0.0
**Auteur**: Hermes Agent
**Date**: 2026-04-30