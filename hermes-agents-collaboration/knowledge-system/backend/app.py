"""
Application Flask pour le Système de Gestion de Connaissances
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_cors import CORS
import json
from pathlib import Path
from datetime import datetime

from search_engine import KnowledgeManager
from database import create_knowledge_item, generate_id

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SECRET_KEY'] = 'hermes-knowledge-system-2026'
app.config['JSON_AS_ASCII'] = False

# Initialisation du gestionnaire de connaissances
knowledge_manager = KnowledgeManager(
    db_path="data/knowledge_db.json",
    index_dir="index/search_index"
)


@app.route('/')
def index():
    """Page d'accueil"""
    return render_template('index.html')


@app.route('/api/stats')
def get_stats():
    """Statistiques du système"""
    try:
        stats = knowledge_manager.get_stats()
        return jsonify({
            'success': True,
            'data': stats
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/knowledge', methods=['GET'])
def get_knowledge():
    """Récupère toutes les connaissances ou une spécifique"""
    try:
        item_id = request.args.get('id')
        category = request.args.get('category')
        tag = request.args.get('tag')
        limit = int(request.args.get('limit', 50))

        if item_id:
            item = knowledge_manager.get_knowledge(item_id)
            if item:
                return jsonify({
                    'success': True,
                    'data': item
                })
            else:
                return jsonify({
                    'success': False,
                    'error': 'Item not found'
                }), 404

        items = knowledge_manager.get_all_knowledge()

        # Filtrer par catégorie
        if category:
            items = [item for item in items if item['category'] == category]

        # Filtrer par tag
        if tag:
            items = [item for item in items if tag in item['tags']]

        # Limiter les résultats
        items = items[:limit]

        return jsonify({
            'success': True,
            'data': items,
            'count': len(items)
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/knowledge', methods=['POST'])
def add_knowledge():
    """Ajoute une nouvelle connaissance"""
    try:
        data = request.get_json()

        # Validation
        required_fields = ['title', 'content', 'category', 'author']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'error': f'Missing required field: {field}'
                }), 400

        # Création de l'item
        success = knowledge_manager.add_knowledge(
            title=data['title'],
            content=data['content'],
            category=data['category'],
            tags=data.get('tags', []),
            author=data['author'],
            source=data.get('source', 'manual')
        )

        if success:
            return jsonify({
                'success': True,
                'message': 'Knowledge added successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to add knowledge'
            }), 500

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/knowledge/<item_id>', methods=['PUT'])
def update_knowledge(item_id):
    """Met à jour une connaissance"""
    try:
        data = request.get_json()

        success = knowledge_manager.update_knowledge(
            item_id=item_id,
            title=data.get('title'),
            content=data.get('content'),
            category=data.get('category'),
            tags=data.get('tags')
        )

        if success:
            return jsonify({
                'success': True,
                'message': 'Knowledge updated successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Item not found or update failed'
            }), 404

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/knowledge/<item_id>', methods=['DELETE'])
def delete_knowledge(item_id):
    """Supprime une connaissance"""
    try:
        success = knowledge_manager.delete_knowledge(item_id)

        if success:
            return jsonify({
                'success': True,
                'message': 'Knowledge deleted successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Item not found'
            }), 404

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/search', methods=['GET'])
def search_knowledge():
    """Recherche dans les connaissances"""
    try:
        query = request.args.get('q', '')
        limit = int(request.args.get('limit', 20))

        # Filtres optionnels
        categories = request.args.getlist('category')
        tags = request.args.getlist('tag')

        if not query:
            return jsonify({
                'success': False,
                'error': 'Query parameter is required'
            }), 400

        results = knowledge_manager.search_knowledge(
            query=query,
            limit=limit,
            categories=categories if categories else None,
            tags=tags if tags else None
        )

        return jsonify({
            'success': True,
            'data': results,
            'count': len(results)
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Récupère toutes les catégories"""
    try:
        categories = knowledge_manager.get_categories()
        return jsonify({
            'success': True,
            'data': categories
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/tags', methods=['GET'])
def get_tags():
    """Récupère tous les tags"""
    try:
        tags = knowledge_manager.get_tags()
        return jsonify({
            'success': True,
            'data': tags
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/index/optimize', methods=['POST'])
def optimize_index():
    """Optimise l'index de recherche"""
    try:
        knowledge_manager.search_engine.optimize()
        return jsonify({
            'success': True,
            'message': 'Index optimized successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/index/sync', methods=['POST'])
def sync_index():
    """Synchronise l'index avec la base de données"""
    try:
        knowledge_manager._sync_index()
        return jsonify({
            'success': True,
            'message': 'Index synchronized successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Gestion des erreurs 404"""
    return jsonify({
        'success': False,
        'error': 'Resource not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Gestion des erreurs 500"""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    # Créer les dossiers nécessaires
    Path('data').mkdir(exist_ok=True)
    Path('index').mkdir(exist_ok=True)

    # Démarrer l'application
    app.run(host='0.0.0.0', port=5000, debug=True)