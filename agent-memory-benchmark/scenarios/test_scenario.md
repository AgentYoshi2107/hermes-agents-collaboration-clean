# Scénario de Test - Développement d'un système d'agents multi-modèles

## Contexte

Ce scénario simule le développement d'un système d'agents multi-modèles sur 8 sessions. Chaque session couvre un aspect différent du projet, permettant de tester différents types de mémoire :

- **Mémoire épisodique** : Conversations passées
- **Mémoire sémantique** : Concepts et relations
- **Mémoire procédurale** : Procédures et étapes

## Sessions

### Session 1 : Introduction au projet

**Date** : 2025-01-15

**Contenu** :
```
User: Je veux développer un système d'agents multi-modèles pour analyser des données financières.
Assistant: C'est un projet ambitieux ! Quels types de données voulez-vous analyser ?
User: Principalement des données de marché, des rapports financiers et des news.
Assistant: Combien de modèles prévoyez-vous d'utiliser ?
User: Je pense utiliser 3 modèles : un pour l'analyse de marché, un pour les rapports, et un pour les news.
Assistant: Quelle sera l'architecture de votre système ?
User: Je vais utiliser une architecture microservices avec un orchestrateur central.
```

**Informations à mémoriser** :
- Projet : Système d'agents multi-modèles pour données financières
- Types de données : Données de marché, rapports financiers, news
- Nombre de modèles : 3 (analyse de marché, rapports, news)
- Architecture : Microservices avec orchestrateur central

---

### Session 2 : Choix des modèles

**Date** : 2025-01-16

**Contenu** :
```
User: J'ai décidé d'utiliser GPT-4 pour l'analyse de marché.
Assistant: Bon choix ! Et pour les rapports financiers ?
User: Je vais utiliser Claude 3 pour les rapports, il est meilleur pour l'analyse de documents.
Assistant: Et pour les news ?
User: Je pense utiliser Gemini Pro pour les news, il a une bonne compréhension du contexte temporel.
Assistant: Avez-vous pensé à l'intégration de ces modèles ?
User: Oui, je vais utiliser LangChain pour orchestrer les appels aux modèles.
```

**Informations à mémoriser** :
- Modèle analyse de marché : GPT-4
- Modèle rapports financiers : Claude 3
- Modèle news : Gemini Pro
- Framework d'orchestration : LangChain

---

### Session 3 : Architecture du système

**Date** : 2025-01-17

**Contenu** :
```
User: J'ai conçu l'architecture avec 4 services principaux.
Assistant: Quels sont ces 4 services ?
User: Un service d'ingestion, un service d'analyse, un service de stockage, et un service d'API.
Assistant: Comment ces services communiquent-ils ?
User: Ils communiquent via RabbitMQ pour les messages asynchrones.
Assistant: Et pour les données synchrones ?
User: J'utilise REST API avec FastAPI pour les communications synchrones.
```

**Informations à mémoriser** :
- Services : Ingestion, Analyse, Stockage, API
- Communication asynchrone : RabbitMQ
- Communication synchrone : REST API avec FastAPI

---

### Session 4 : Implémentation

**Date** : 2025-01-18

**Contenu** :
```
User: J'ai commencé l'implémentation du service d'ingestion.
Assistant: Quelle technologie utilisez-vous ?
User: J'utilise Python avec FastAPI pour le service d'ingestion.
Assistant: Et pour la base de données ?
User: J'utilise PostgreSQL pour le stockage des données brutes.
Assistant: Comment gérez-vous le cache ?
User: J'utilise Redis pour le cache des résultats fréquemment demandés.
```

**Informations à mémoriser** :
- Service ingestion : Python + FastAPI
- Base de données : PostgreSQL
- Cache : Redis

---

### Session 5 : Tests

**Date** : 2025-01-19

**Contenu** :
```
User: J'ai écrit des tests unitaires pour tous les services.
Assistant: Quel framework de tests utilisez-vous ?
User: J'utilise pytest pour les tests unitaires.
Assistant: Et pour les tests d'intégration ?
User: J'utilise pytest avec des fixtures Docker pour les tests d'intégration.
Assistant: Quelle couverture de code visez-vous ?
User: Je vise une couverture de 80% minimum.
```

**Informations à mémoriser** :
- Framework tests unitaires : pytest
- Framework tests intégration : pytest + Docker
- Couverture cible : 80%

---

### Session 6 : Déploiement

**Date** : 2025-01-20

**Contenu** :
```
User: Je prépare le déploiement en production.
Assistant: Quelle plateforme de déploiement utilisez-vous ?
User: Je vais déployer sur AWS avec Kubernetes.
Assistant: Comment gérez-vous le CI/CD ?
User: J'utilise GitHub Actions pour le CI/CD.
Assistant: Et pour le monitoring ?
User: J'utilise Prometheus et Grafana pour le monitoring.
```

**Informations à mémoriser** :
- Plateforme déploiement : AWS + Kubernetes
- CI/CD : GitHub Actions
- Monitoring : Prometheus + Grafana

---

### Session 7 : Optimisation

**Date** : 2025-01-21

**Contenu** :
```
User: J'ai identifié plusieurs goulots d'étranglement.
Assistant: Quels sont-ils ?
User: Le service d'analyse est trop lent, il faut l'optimiser.
Assistant: Comment comptez-vous l'optimiser ?
User: Je vais mettre en place du caching avec Redis et paralléliser les traitements.
Assistant: Et pour le service d'ingestion ?
User: Le service d'ingestion est déjà performant, pas besoin d'optimisation.
```

**Informations à mémoriser** :
- Problème : Service d'analyse trop lent
- Solution : Caching Redis + parallélisation
- Service ingestion : Déjà performant

---

### Session 8 : Conclusion

**Date** : 2025-01-22

**Contenu** :
```
User: Le projet est terminé et en production.
Assistant: Félicitations ! Quels sont les résultats ?
User: Le système traite 10,000 requêtes par jour avec une latence moyenne de 200ms.
Assistant: Quels sont les prochains projets ?
User: Je vais travailler sur l'ajout de modèles spécialisés pour d'autres types de données.
Assistant: Excellent ! N'hésitez pas si vous avez besoin d'aide.
```

**Informations à mémoriser** :
- Statut : En production
- Performance : 10,000 requêtes/jour, latence 200ms
- Prochain projet : Modèles spécialisés pour d'autres types de données

---

## Questions de test

Pour chaque session, on pose des questions pour tester la mémoire :

### Session 1
1. Quel est le nom du projet ?
2. Combien de modèles prévoyez-vous d'utiliser ?
3. Quelle est l'architecture du système ?

### Session 2
4. Quel modèle utilisez-vous pour l'analyse de marché ?
5. Quel modèle utilisez-vous pour les rapports financiers ?
6. Quel framework d'orchestration utilisez-vous ?

### Session 3
7. Quels sont les 4 services principaux ?
8. Comment les services communiquent-ils de manière asynchrone ?
9. Comment les services communiquent-ils de manière synchrone ?

### Session 4
10. Quelle technologie utilisez-vous pour le service d'ingestion ?
11. Quelle base de données utilisez-vous ?
12. Comment gérez-vous le cache ?

### Session 5
13. Quel framework de tests utilisez-vous ?
14. Quelle couverture de code visez-vous ?

### Session 6
15. Sur quelle plateforme déployez-vous ?
16. Comment gérez-vous le CI/CD ?
17. Quels outils utilisez-vous pour le monitoring ?

### Session 7
18. Quel est le problème identifié ?
19. Comment comptez-vous l'optimiser ?

### Session 8
20. Quelle est la performance du système ?
21. Quels sont les prochains projets ?

---

## Réponses attendues

1. Système d'agents multi-modèles pour données financières
2. 3 modèles
3. Microservices avec orchestrateur central
4. GPT-4
5. Claude 3
6. LangChain
7. Ingestion, Analyse, Stockage, API
8. RabbitMQ
9. REST API avec FastAPI
10. Python avec FastAPI
11. PostgreSQL
12. Redis
13. pytest
14. 80%
15. AWS avec Kubernetes
16. GitHub Actions
17. Prometheus et Grafana
18. Service d'analyse trop lent
19. Caching Redis + parallélisation
20. 10,000 requêtes/jour, latence 200ms
21. Modèles spécialisés pour d'autres types de données

---

## Types de mémoire testés

### Mémoire épisodique
- Conversations passées
- Détails des sessions précédentes
- Ordre chronologique

### Mémoire sémantique
- Concepts et relations
- Architecture et composants
- Technologies utilisées

### Mémoire procédurale
- Procédures et étapes
- Comment faire les choses
- Processus de développement

---

## Métriques

- **Précision** : Nombre de réponses correctes / Nombre total de questions
- **Cohérence** : Absence de contradictions entre les réponses
- **Vitesse** : Temps de réponse pour chaque question
- **Complétude** : Nombre d'informations rappelées / Nombre total d'informations
