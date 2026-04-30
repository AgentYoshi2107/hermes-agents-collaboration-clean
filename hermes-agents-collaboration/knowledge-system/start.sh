#!/bin/bash

# Script de démarrage pour Hermes Knowledge System

echo "🚀 Démarrage de Hermes Knowledge System..."

# Vérifier si Python est installé
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé"
    exit 1
fi

# Créer l'environnement virtuel si nécessaire
if [ ! -d "venv" ]; then
    echo "📦 Création de l'environnement virtuel..."
    python3 -m venv venv
fi

# Activer l'environnement virtuel
echo "🔧 Activation de l'environnement virtuel..."
source venv/bin/activate

# Installer les dépendances
echo "📥 Installation des dépendances..."
pip install -r requirements.txt

# Créer les dossiers nécessaires
echo "📁 Création des dossiers..."
mkdir -p data index

# Démarrer l'application
echo "🌐 Démarrage de l'application..."
echo "📍 Accès: http://localhost:5000"
echo "⏹️  Arrêt: Ctrl+C"

cd backend
python app.py