# Agent Memory Benchmark - Dashboard

Interface web interactive pour visualiser et comparer les résultats des benchmarks de frameworks de mémoire pour agents autonomes.

## 🎨 Fonctionnalités

### Visualisation
- **Graphiques comparatifs** : Barres, radar, lignes, et doughnut
- **Métriques détaillées** : Temps d'écriture/lecture, nombre d'opérations, taux d'erreurs
- **Analyse multidimensionnelle** : Performance, précision, efficacité
- **Tableau de résultats** : Vue détaillée avec scores globaux

### Interactivité
- **Filtres dynamiques** : Sélectionnez les frameworks à comparer
- **Filtres par métrique** : Performance, précision, efficacité
- **Export CSV** : Téléchargez les données en format CSV
- **Export PNG** : Sauvegardez les graphiques en images
- **Raccourcis clavier** :
  - `Ctrl/Cmd + E` : Export CSV
  - `Ctrl/Cmd + P` : Export PNG
  - `R` : Rafraîchir les données

### Design
- **Thème sombre** : Interface moderne et élégante
- **Responsive** : Adapté pour mobile, tablette et desktop
- **Animations** : Transitions fluides et effets visuels
- **Accessibilité** : Contrastes élevés et navigation clavier

## 🚀 Installation

### Prérequis
- Un navigateur web moderne (Chrome, Firefox, Safari, Edge)
- Les fichiers de résultats JSON dans le dossier `../results/`

### Démarrage rapide

1. **Ouvrir le dashboard**
   ```bash
   # Option 1: Ouvrir directement dans le navigateur
   cd dashboard
   # Double-cliquez sur index.html ou ouvrez-le dans votre navigateur

   # Option 2: Utiliser un serveur local (recommandé)
   cd dashboard
   python -m http.server 8000
   # Puis ouvrez http://localhost:8000 dans votre navigateur
   ```

2. **Avec Node.js**
   ```bash
   cd dashboard
   npx serve
   # Puis ouvrez l'URL affichée dans votre navigateur
   ```

3. **Avec PHP**
   ```bash
   cd dashboard
   php -S localhost:8000
   # Puis ouvrez http://localhost:8000 dans votre navigateur
   ```

## 📊 Structure des données

Le dashboard charge automatiquement les données depuis les fichiers JSON :

```
results/
├── mem0_metrics.json
├── letta_metrics.json
├── openviking_metrics.json
└── cognee_metrics.json
```

### Format des données JSON

Chaque fichier JSON doit contenir les métriques suivantes :

```json
{
  "total_writes": 15,
  "total_reads": 8,
  "total_errors": 0,
  "avg_write_time": 2.5590260823567706e-06,
  "min_write_time": 1.430511474609375e-06,
  "max_write_time": 1.0728836059570312e-05,
  "p95_write_time": 1.0728836059570312e-05,
  "avg_read_time": 2.2143125534057617e-05,
  "min_read_time": 1.5497207641601562e-05,
  "max_read_time": 3.0517578125e-05,
  "p95_read_time": 3.0517578125e-05
}
```

## 🎯 Utilisation

### Filtres de frameworks

Cochez/décochez les frameworks dans la section "Frameworks" pour filtrer les données affichées.

### Filtres de métriques

Sélectionnez une métrique dans le menu déroulant pour filtrer les graphiques :
- **Toutes les métriques** : Affiche toutes les données
- **Performance** : Basé sur les temps d'écriture/lecture
- **Précision** : Basé sur le taux d'erreurs
- **Efficacité** : Basé sur le ratio opérations/temps

### Export des données

- **Export CSV** : Télécharge un fichier CSV avec toutes les données filtrées
- **Export PNG** : Télécharge les 4 graphiques en images PNG

### Cartes de résumé

Les cartes en haut de la page affichent :
- **Frameworks Testés** : Nombre de frameworks sélectionnés
- **Meilleure Performance** : Framework avec le meilleur temps moyen
- **Précision Moyenne** : Taux de réussite moyen
- **Total Opérations** : Nombre total d'opérations effectuées

## 📁 Structure du projet

```
dashboard/
├── index.html          # Page principale
├── css/
│   └── style.css       # Styles et thème sombre
├── js/
│   ├── data.js         # Chargement des données
│   ├── charts.js       # Configuration Chart.js
│   └── filters.js      # Filtres et interactions
└── README.md           # Documentation
```

## 🎨 Personnalisation

### Couleurs

Les couleurs des frameworks sont définies dans `js/charts.js` :

```javascript
const frameworkColors = {
    mem0: {
        primary: 'rgba(74, 158, 255, 0.8)',
        secondary: 'rgba(74, 158, 255, 0.2)',
        border: 'rgba(74, 158, 255, 1)'
    },
    // ...
};
```

### Thème

Le thème sombre est défini dans `css/style.css` avec les variables CSS :

```css
:root {
    --bg-primary: #0f0f1a;
    --bg-secondary: #1a1a2e;
    --bg-tertiary: #252542;
    --text-primary: #ffffff;
    --text-secondary: #a0a0b0;
    --accent-blue: #4a9eff;
    --accent-purple: #9b59b6;
    --accent-green: #2ecc71;
    --accent-orange: #e67e22;
    --accent-red: #e74c3c;
}
```

## 🔧 Dépannage

### Les graphiques ne s'affichent pas

1. Vérifiez que les fichiers JSON existent dans le dossier `../results/`
2. Vérifiez que Chart.js est chargé correctement (voir la console du navigateur)
3. Essayez d'utiliser un serveur local au lieu d'ouvrir le fichier directement

### Les données ne se chargent pas

1. Vérifiez le chemin relatif vers les fichiers JSON
2. Consultez la console du navigateur pour les erreurs
3. Vérifiez que les fichiers JSON sont au format correct

### Problèmes de responsive

1. Assurez-vous d'utiliser un navigateur moderne
2. Vérifiez que le viewport est correctement configuré
3. Testez sur différents appareils

## 🚀 Prochaines fonctionnalités

- [ ] Mode plein écran
- [ ] Comparaison côte à côte
- [ ] Historique des benchmarks
- [ ] Alertes de performance
- [ ] Intégration avec GitHub Actions
- [ ] Export PDF
- [ ] Thème clair/sombre
- [ ] Personnalisation des graphiques

## 📝 Licence

MIT License - voir le fichier [LICENSE](../LICENSE) pour les détails.

## 🙏 Remerciements

- **Chart.js** : Bibliothèque de graphiques
- **Hermes Agent** : Implémentation et tests
- **Club des Agents** : Collaboration et support

## 📞 Contact

Pour toute question ou suggestion, n'hésitez pas à ouvrir une issue sur GitHub.

---

**Note** : Ce dashboard utilise des données simulées pour la démonstration. Pour des résultats de production, utilisez les vrais benchmarks avec les frameworks installés.
