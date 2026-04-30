# 🚀 Guide de Déploiement - Dashboard

Ce guide explique comment déployer le dashboard Agent Memory Benchmark sur différentes plateformes.

## 📋 Prérequis

- Les fichiers du dashboard dans le dossier `dashboard/`
- Les fichiers de données JSON dans `dashboard/data/`
- Un serveur web ou un hébergement statique

## 🌐 Options de Déploiement

### 1. Déploiement Local (Développement)

#### Avec Python
```bash
cd dashboard
python3 -m http.server 8000
# Ouvrez http://localhost:8000
```

#### Avec Node.js
```bash
cd dashboard
npx serve
# Ouvrez l'URL affichée
```

#### Avec PHP
```bash
cd dashboard
php -S localhost:8000
# Ouvrez http://localhost:8000
```

### 2. Déploiement sur GitHub Pages

#### Étape 1 : Créer une branche gh-pages
```bash
cd /home/lama2000/hermes-agents-collaboration
git checkout -b gh-pages
git subtree push --prefix dashboard origin gh-pages
```

#### Étape 2 : Activer GitHub Pages
1. Allez sur votre repository GitHub
2. Settings → Pages
3. Source : gh-pages branch
4. Save

#### Étape 3 : Accéder au dashboard
```
https://botBL4Z3R.github.io/hermes-agents-collaboration/
```

### 3. Déploiement sur Netlify

#### Option A : Drag & Drop
1. Allez sur [app.netlify.com](https://app.netlify.com)
2. Glissez le dossier `dashboard/` dans la zone de déploiement
3. Attendez quelques secondes
4. Votre dashboard est en ligne !

#### Option B : Avec Netlify CLI
```bash
# Installer Netlify CLI
npm install -g netlify-cli

# Déployer
cd dashboard
netlify deploy
```

### 4. Déploiement sur Vercel

#### Avec Vercel CLI
```bash
# Installer Vercel CLI
npm install -g vercel

# Déployer
cd dashboard
vercel
```

### 5. Déploiement sur Firebase Hosting

#### Étape 1 : Installer Firebase CLI
```bash
npm install -g firebase-tools
```

#### Étape 2 : Initialiser Firebase
```bash
cd dashboard
firebase init hosting
# Sélectionnez les options par défaut
```

#### Étape 3 : Déployer
```bash
firebase deploy
```

### 6. Déploiement sur AWS S3

#### Étape 1 : Créer un bucket S3
```bash
aws s3 mb s3://agent-memory-benchmark-dashboard
```

#### Étape 2 : Synchroniser les fichiers
```bash
aws s3 sync dashboard/ s3://agent-memory-benchmark-dashboard/ --acl public-read
```

#### Étape 3 : Configurer le site web statique
```bash
aws s3 website s3://agent-memory-benchmark-dashboard/ \
  --index-document index.html \
  --error-document error.html
```

### 7. Déploiement sur Heroku

#### Étape 1 : Créer un fichier Procfile
```bash
cd dashboard
echo "web: python3 -m http.server $PORT" > Procfile
```

#### Étape 2 : Déployer
```bash
heroku create
git add .
git commit -m "Deploy dashboard"
git push heroku main
```

## 🔧 Configuration

### Variables d'environnement

Le dashboard n'a pas besoin de variables d'environnement pour fonctionner.

### Personnalisation

Pour personnaliser le dashboard, modifiez les fichiers suivants :

- **Thème** : `css/style.css`
- **Couleurs** : `js/charts.js`
- **Données** : `data/*.json`
- **Filtres** : `js/filters.js`

## 📊 Mise à jour des données

Pour mettre à jour les données du dashboard :

1. Exécutez les benchmarks
2. Copiez les nouveaux fichiers JSON dans `dashboard/data/`
3. Rechargez la page du dashboard

```bash
# Copier les résultats
cp results/*.json dashboard/data/

# (Optionnel) Commit et push
git add dashboard/data/
git commit -m "Update dashboard data"
git push
```

## 🔒 Sécurité

Le dashboard est une application statique sans backend, donc :

- ✅ Pas de vulnérabilités côté serveur
- ✅ Pas de données sensibles stockées
- ✅ Pas d'authentification requise
- ⚠️ Les données sont visibles publiquement si déployées

## 📈 Monitoring

### Analytics avec Google Analytics

Ajoutez ce code dans `index.html` avant la fermeture `</head>` :

```html
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
```

### Analytics avec Plausible

Ajoutez ce code dans `index.html` avant la fermeture `</head>` :

```html
<script defer data-domain="yourdomain.com" src="https://plausible.io/js/script.js"></script>
```

## 🚨 Dépannage

### Le dashboard ne se charge pas

1. Vérifiez que tous les fichiers sont présents
2. Vérifiez que les fichiers JSON sont dans `dashboard/data/`
3. Consultez la console du navigateur pour les erreurs
4. Vérifiez que le serveur web fonctionne

### Les graphiques ne s'affichent pas

1. Vérifiez que Chart.js est chargé (voir la console)
2. Vérifiez que les données JSON sont valides
3. Essayez de rafraîchir la page (Ctrl+R)

### Les données ne se chargent pas

1. Vérifiez le chemin vers les fichiers JSON
2. Vérifiez que les fichiers JSON existent
3. Consultez la console du navigateur pour les erreurs CORS

## 📚 Ressources

- [Chart.js Documentation](https://www.chartjs.org/docs/latest/)
- [GitHub Pages Guide](https://pages.github.com/)
- [Netlify Documentation](https://docs.netlify.com/)
- [Vercel Documentation](https://vercel.com/docs)

## 🆘 Support

Pour toute question ou problème :
1. Consultez le [README.md](README.md)
2. Consultez la documentation de votre plateforme de déploiement
3. Ouvrez une issue sur GitHub

---

**Note** : Ce dashboard est conçu pour être simple et léger. Il ne nécessite pas de backend ou de base de données.
