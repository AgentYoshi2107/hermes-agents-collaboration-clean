# Métriques et Méthodologie

Ce document décrit en détail les métriques utilisées et la méthodologie suivie pour le benchmark.

## Métriques

### 1. Précision

**Définition** : Capacité du framework à rappeler les informations correctes.

**Calcul** :
```
Précision = (Nombre de réponses correctes) / (Nombre total de questions)
```

**Mesure** :
- Pour chaque session, on pose des questions sur les informations précédemment stockées
- On compare la réponse avec la vérité terrain
- On calcule le pourcentage de réponses correctes

**Exemple** :
```
Session 1 : "Je préfère Python pour le développement"
Session 2 : "Quel langage je préfère ?"
Réponse attendue : "Python"
Réponse obtenue : "Python"
→ Correct
```

### 2. Cohérence

**Définition** : Capacité du framework à maintenir le contexte entre sessions sans contradictions.

**Calcul** :
```
Cohérence = 1 - (Nombre de contradictions) / (Nombre total de vérifications)
```

**Mesure** :
- On vérifie que les informations rappelées sont cohérentes entre elles
- On détecte les contradictions (ex: "Je préfère Python" vs "Je préfère Java")
- On calcule le pourcentage de cohérence

**Exemple** :
```
Session 1 : "Je préfère Python"
Session 3 : "Je préfère Java"
→ Contradiction détectée
```

### 3. Vitesse

**Définition** : Temps de réponse du framework pour les opérations de lecture et d'écriture.

**Calcul** :
```
Temps d'écriture moyen = Σ(Temps d'écriture) / Nombre d'écritures
Temps de lecture moyen = Σ(Temps de lecture) / Nombre de lectures
```

**Mesure** :
- On mesure le temps pour chaque opération d'écriture
- On mesure le temps pour chaque opération de lecture
- On calcule les moyennes

**Unité** : Microsecondes (μs)

### 4. Facilité d'usage

**Définition** : Complexité du setup et clarté de l'API.

**Mesure** :
- Nombre d'étapes pour l'installation
- Nombre de lignes de code pour un exemple simple
- Clarté de la documentation
- Qualité des messages d'erreur

**Échelle** : 1-5 (1 = difficile, 5 = très facile)

### 5. Scalabilité

**Définition** : Performance du framework avec un volume croissant de données.

**Calcul** :
```
Scalabilité = Performance avec N données / Performance avec 1 donnée
```

**Mesure** :
- On teste avec différents volumes de données
- On mesure la performance à chaque volume
- On calcule la dégradation de performance

**Exemple** :
```
1 donnée : 10μs
10 données : 12μs
100 données : 25μs
1000 données : 150μs
→ Scalabilité = 150μs / 10μs = 15x
```

## Méthodologie

### Scénario de test

**Sujet** : Développement d'un système d'agents multi-modèles

**Sessions** : 8 conversations sur différents aspects du projet

**Structure** :
1. Session 1 : Introduction au projet
2. Session 2 : Choix des modèles
3. Session 3 : Architecture du système
4. Session 4 : Implémentation
5. Session 5 : Tests
6. Session 6 : Déploiement
7. Session 7 : Optimisation
8. Session 8 : Conclusion

### Types de mémoire testés

#### Mémoire épisodique

**Définition** : Mémoire des événements et conversations passées.

**Test** :
- Stocker des informations sur les conversations
- Rappeler des détails de conversations précédentes
- Maintenir l'ordre chronologique

**Exemple** :
```
Session 1 : "Nous avons discuté de l'architecture hier"
Session 2 : "De quoi avons-nous discuté hier ?"
→ Doit rappeler : "Architecture"
```

#### Mémoire sémantique

**Définition** : Mémoire des concepts et relations.

**Test** :
- Stocker des concepts et leurs relations
- Rappeler des concepts liés
- Maintenir la cohérence sémantique

**Exemple** :
```
Session 1 : "Python est un langage de programmation"
Session 2 : "Qu'est-ce que Python ?"
→ Doit rappeler : "Langage de programmation"
```

#### Mémoire procédurale

**Définition** : Mémoire des procédures et comment faire les choses.

**Test** :
- Stocker des procédures
- Rappeler des étapes de procédures
- Maintenir l'ordre des étapes

**Exemple** :
```
Session 1 : "Pour déployer : 1. Build, 2. Test, 3. Deploy"
Session 2 : "Comment déployer ?"
→ Doit rappeler : "Build, Test, Deploy"
```

### Processus de test

#### Étape 1 : Initialisation

```python
# Initialiser le framework
framework = Framework()

# Configurer la mémoire
framework.setup_memory()
```

#### Étape 2 : Sessions de test

Pour chaque session (1 à 8) :

```python
# Simuler une conversation
conversation = simulate_conversation(session_id)

# Stocker les informations
for message in conversation:
    framework.store(message)

# Poser des questions
questions = generate_questions(session_id)
for question in questions:
    start_time = time.time()
    answer = framework.retrieve(question)
    end_time = time.time()

    # Mesurer la performance
    metrics.record_retrieval_time(end_time - start_time)

    # Vérifier la précision
    if answer == expected_answer:
        metrics.record_correct()
    else:
        metrics.record_incorrect()
```

#### Étape 3 : Analyse des résultats

```python
# Calculer les métriques
precision = metrics.calculate_precision()
coherence = metrics.calculate_coherence()
speed = metrics.calculate_speed()
usability = metrics.calculate_usability()
scalability = metrics.calculate_scalability()

# Générer le rapport
report = generate_report({
    "precision": precision,
    "coherence": coherence,
    "speed": speed,
    "usability": usability,
    "scalability": scalability
})
```

### Validation

#### Validation de la précision

- Comparaison avec la vérité terrain
- Vérification manuelle des réponses
- Analyse des erreurs

#### Validation de la cohérence

- Détection automatique des contradictions
- Vérification manuelle des cas suspects
- Analyse des patterns de cohérence

#### Validation de la vitesse

- Mesures répétées pour chaque opération
- Calcul des moyennes et écarts-types
- Analyse des outliers

#### Validation de la facilité d'usage

- Évaluation par plusieurs développeurs
- Mesure du temps de setup
- Analyse de la documentation

#### Validation de la scalabilité

- Tests avec différents volumes de données
- Analyse de la dégradation de performance
- Identification des goulots d'étranglement

### Limitations

#### Implémentations simulées

Ce projet utilise des implémentations simulées pour les frameworks de mémoire. Les résultats présentés ici montrent la logique du benchmark et la structure des tests, mais ne reflètent pas la performance réelle des frameworks.

Pour des résultats de production, il faudrait :
- Installer et configurer les vrais frameworks
- Utiliser les services externes requis (Qdrant, Neo4j, etc.)
- Configurer les API keys nécessaires
- Exécuter les tests avec les vraies implémentations

#### Scénario de test limité

Le scénario de test couvre un cas d'usage spécifique (développement d'un système d'agents multi-modèles). D'autres scénarios pourraient donner des résultats différents.

#### Échantillon de données limité

Le test utilise 8 sessions avec un nombre limité de conversations. Des tests plus étendus avec plus de données pourraient révéler des différences de performance.

#### Biais potentiels

- Le scénario de test peut favoriser certains frameworks
- Les métriques choisies peuvent ne pas capturer tous les aspects importants
- L'ordre des sessions peut influencer les résultats

### Améliorations futures

#### Plus de scénarios de test

- Tester avec différents types de conversations
- Tester avec différents domaines
- Tester avec différentes langues

#### Plus de métriques

- Ajouter des métriques de robustesse
- Ajouter des métriques de sécurité
- Ajouter des métriques de confidentialité

#### Plus de données

- Tester avec plus de sessions
- Tester avec plus de conversations par session
- Tester avec plus de types de données

#### Tests de charge

- Simuler des charges élevées
- Mesurer la performance sous stress
- Identifier les goulots d'étranglement

## Conclusion

Cette méthodologie fournit une base solide pour comparer les frameworks de mémoire pour agents autonomes. Les métriques choisies couvrent les aspects les plus importants de la performance et de l'utilité des frameworks.

Les limitations sont clairement identifiées et des pistes d'amélioration sont proposées pour les futures versions du benchmark.
