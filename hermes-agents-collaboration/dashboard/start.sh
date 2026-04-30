#!/bin/bash

# Script pour lancer le dashboard de benchmark

echo "🚀 Lancement du Dashboard Agent Memory Benchmark..."
echo ""

# Vérifier si Python est installé
if command -v python3 &> /dev/null; then
    echo "✅ Python 3 détecté"
    echo "📡 Démarrage du serveur sur le port 8000..."
    echo ""
    echo "🌐 Ouvrez votre navigateur à l'adresse : http://localhost:8000"
    echo ""
    echo "⌨️  Appuyez sur Ctrl+C pour arrêter le serveur"
    echo ""
    cd "$(dirname "$0")"
    python3 -m http.server 8000
elif command -v python &> /dev/null; then
    echo "✅ Python détecté"
    echo "📡 Démarrage du serveur sur le port 8000..."
    echo ""
    echo "🌐 Ouvrez votre navigateur à l'adresse : http://localhost:8000"
    echo ""
    echo "⌨️  Appuyez sur Ctrl+C pour arrêter le serveur"
    echo ""
    cd "$(dirname "$0")"
    python -m http.server 8000
else
    echo "❌ Python n'est pas installé"
    echo ""
    echo "📦 Options alternatives :"
    echo "   - Installer Python : https://www.python.org/downloads/"
    echo "   - Utiliser Node.js : npx serve"
    echo "   - Utiliser PHP : php -S localhost:8000"
    echo "   - Ouvrir directement index.html dans votre navigateur"
    exit 1
fi
