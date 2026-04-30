# 🚀 GitHub Pages Setup Guide

Ce guide explique comment activer et configurer GitHub Pages pour le dashboard.

## ✅ Déploiement déjà effectué

La branche `gh-pages` a été créée avec le contenu du dossier `dashboard/`.

## 📋 Étapes pour activer GitHub Pages

### 1. Aller sur les settings du repository

1. Ouvrez votre repository sur GitHub
2. Cliquez sur **Settings** (⚙️)
3. Dans le menu de gauche, cliquez sur **Pages**

### 2. Configurer la source

1. **Source** : Sélectionnez **Deploy from a branch**
2. **Branch** : Sélectionnez **gh-pages**
3. **Folder** : Laissez **/(root)**
4. Cliquez sur **Save**

### 3. Attendre le déploiement

GitHub va déployer votre site en quelques minutes. Vous verrez apparaître :
- Une URL comme : `https://botBL4Z3R.github.io/hermes-agents-collaboration/`
- Un statut "Deployed" en vert

### 4. Accéder au dashboard

Une fois déployé, le dashboard sera accessible à :
```
https://botBL4Z3R.github.io/hermes-agents-collaboration/
```

## 🔧 Configuration avancée

### Personnaliser le domaine

Vous pouvez utiliser un domaine personnalisé :
1. Dans Settings → Pages
2. Cliquez sur **Custom domain**
3. Entrez votre domaine (ex: `benchmark.example.com`)
4. Configurez les DNS selon les instructions de GitHub

### Forcer le HTTPS

1. Dans Settings → Pages
2. Cochez **Enforce HTTPS**
3. Attendez que le certificat SSL soit généré

### Activer les workflows GitHub Actions

Pour activer les workflows CI/CD automatiques :

1. **Mettre à jour le token GitHub** :
   - Allez sur GitHub Settings → Developer settings → Personal access tokens
   - Créez ou modifiez votre token
   - Cochez le scope **workflow**
   - Sauvegardez et mettez à jour votre config git locale

2. **Pousser les workflows** :
   ```bash
   git add .github/
   git commit -m "Add GitHub Actions workflows"
   git push origin main
   ```

3. **Activer GitHub Actions** :
   - Allez sur Actions tab du repository
   - Cliquez sur **I understand my workflows, go ahead and enable them**

## 📊 Vérifier le déploiement

### Vérifier que le site est en ligne

```bash
curl -I https://botBL4Z3R.github.io/hermes-agents-collaboration/
```

Vous devriez voir un statut `200 OK`.

### Vérifier les fichiers

```bash
curl https://botBL4Z3R.github.io/hermes-agents-collaboration/data/mem0_metrics.json
```

Vous devriez voir le contenu du fichier JSON.

## 🐛 Dépannage

### Le site ne s'affiche pas

1. Vérifiez que la branche `gh-pages` existe :
   ```bash
   git branch -r | grep gh-pages
   ```

2. Vérifiez les settings GitHub Pages :
   - Source: gh-pages branch
   - Folder: /(root)

3. Consultez les logs de déploiement :
   - Settings → Pages
   - Cliquez sur le lien "View deployment"

### Erreur 404

1. Vérifiez que le fichier `index.html` existe à la racine
2. Vérifiez que le fichier `.nojekyll` existe (désactive Jekyll)
3. Attendez quelques minutes que le déploiement se termine

### Les données ne se chargent pas

1. Vérifiez que les fichiers JSON existent dans `data/`
2. Vérifiez les chemins dans `js/data.js`
3. Consultez la console du navigateur pour les erreurs

## 🎯 Prochaines étapes

Une fois GitHub Pages activé :

1. ✅ **Dashboard accessible publiquement**
2. 🔄 **Activer GitHub Actions** pour les tests automatiques
3. 📊 **Intégrer les vrais SDKs** pour des données réelles
4. 🚀 **Ajouter plus de frameworks** au benchmark

## 📚 Ressources

- [GitHub Pages Documentation](https://docs.github.com/en/pages)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Custom Domains Guide](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site)

---

**Note** : Le déploiement GitHub Pages est déjà configuré avec la branche `gh-pages`. Il ne reste plus qu'à l'activer dans les settings du repository !
