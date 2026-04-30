"""
Moteur de recherche全文 avec Whoosh
"""

import os
from pathlib import Path
from typing import List, Dict, Optional
from whoosh.index import create_in, exists_in, open_dir
from whoosh.fields import Schema, TEXT, ID, KEYWORD, DATETIME
from whoosh.qparser import MultifieldParser, OrGroup
from whoosh.query import Query
from datetime import datetime

from database import KnowledgeItem, KnowledgeDatabase


class SearchEngine:
    """Moteur de recherche全文 pour les connaissances"""

    def __init__(self, index_dir: str = "index/search_index"):
        self.index_dir = Path(index_dir)
        self.index_dir.mkdir(parents=True, exist_ok=True)
        self.schema = self._create_schema()
        self.index = self._get_or_create_index()
        self.writer = None

    def _create_schema(self) -> Schema:
        """Crée le schéma d'indexation"""
        return Schema(
            id=ID(stored=True, unique=True),
            title=TEXT(stored=True),
            content=TEXT(stored=True),
            category=KEYWORD(stored=True),
            tags=KEYWORD(stored=True, commas=True),
            author=TEXT(stored=True),
            created_at=DATETIME(stored=True),
            updated_at=DATETIME(stored=True),
            source=TEXT(stored=True)
        )

    def _get_or_create_index(self):
        """Crée ou ouvre l'index"""
        if exists_in(str(self.index_dir)):
            return open_dir(str(self.index_dir))
        else:
            return create_in(str(self.index_dir), self.schema)

    def index_item(self, item: KnowledgeItem):
        """Indexe un élément de connaissance"""
        writer = self.index.writer()
        try:
            # Parse dates
            created_at = datetime.fromisoformat(item.created_at.replace('Z', '+00:00'))
            updated_at = datetime.fromisoformat(item.updated_at.replace('Z', '+00:00'))

            writer.update_document(
                id=item.id,
                title=item.title,
                content=item.content,
                category=item.category,
                tags=','.join(item.tags),
                author=item.author,
                created_at=created_at,
                updated_at=updated_at,
                source=item.source
            )
            writer.commit()
        except Exception as e:
            writer.cancel()
            raise Exception(f"Erreur lors de l'indexation: {e}")

    def index_batch(self, items: List[KnowledgeItem]):
        """Indexe plusieurs éléments en lot"""
        writer = self.index.writer()
        try:
            for item in items:
                try:
                    created_at = datetime.fromisoformat(item.created_at.replace('Z', '+00:00'))
                    updated_at = datetime.fromisoformat(item.updated_at.replace('Z', '+00:00'))

                    writer.update_document(
                        id=item.id,
                        title=item.title,
                        content=item.content,
                        category=item.category,
                        tags=','.join(item.tags),
                        author=item.author,
                        created_at=created_at,
                        updated_at=updated_at,
                        source=item.source
                    )
                except Exception as e:
                    print(f"Erreur lors de l'indexation de {item.id}: {e}")
                    continue
            writer.commit()
        except Exception as e:
            writer.cancel()
            raise Exception(f"Erreur lors de l'indexation par lot: {e}")

    def search(self, query_string: str, limit: int = 20,
               categories: List[str] = None,
               tags: List[str] = None) -> List[Dict]:
        """
        Effectue une recherche全文

        Args:
            query_string: Chaîne de recherche
            limit: Nombre maximum de résultats
            categories: Filtrer par catégories
            tags: Filtrer par tags

        Returns:
            Liste des résultats avec scores
        """
        searcher = self.index.searcher()
        parser = MultifieldParser(["title", "content"], self.index.schema,
                                   group=OrGroup)

        try:
            query = parser.parse(query_string)
            results = searcher.search_page(query, 1, pagelen=limit)

            # Filtrer par catégories si spécifié
            if categories:
                filtered_results = []
                for hit in results:
                    if hit['category'] in categories:
                        filtered_results.append(hit)
                results = filtered_results

            # Filtrer par tags si spécifié
            if tags:
                filtered_results = []
                for hit in results:
                    hit_tags = hit.get('tags', '').split(',')
                    if any(tag in hit_tags for tag in tags):
                        filtered_results.append(hit)
                results = filtered_results

            # Formater les résultats
            formatted_results = []
            for hit in results:
                formatted_results.append({
                    'id': hit['id'],
                    'title': hit['title'],
                    'content': hit['content'][:500] + '...' if len(hit['content']) > 500 else hit['content'],
                    'category': hit['category'],
                    'tags': hit.get('tags', '').split(','),
                    'author': hit['author'],
                    'score': hit.score,
                    'created_at': hit['created_at'].isoformat() if hit['created_at'] else None,
                    'updated_at': hit['updated_at'].isoformat() if hit['updated_at'] else None
                })

            return formatted_results

        except Exception as e:
            print(f"Erreur lors de la recherche: {e}")
            return []
        finally:
            searcher.close()

    def delete_item(self, item_id: str):
        """Supprime un élément de l'index"""
        writer = self.index.writer()
        try:
            writer.delete_by_term('id', item_id)
            writer.commit()
        except Exception as e:
            writer.cancel()
            raise Exception(f"Erreur lors de la suppression: {e}")

    def optimize(self):
        """Optimise l'index pour de meilleures performances"""
        writer = self.index.writer()
        try:
            writer.commit(optimize=True)
        except Exception as e:
            writer.cancel()
            raise Exception(f"Erreur lors de l'optimisation: {e}")

    def get_index_stats(self) -> Dict:
        """Retourne des statistiques sur l'index"""
        searcher = self.index.searcher()
        try:
            return {
                'doc_count': searcher.doc_count(),
                'field_names': list(self.index.schema.names()),
                'index_size': sum(f.stat().st_size for f in self.index_dir.glob('*'))
            }
        finally:
            searcher.close()


class KnowledgeManager:
    """Gestionnaire principal combinant base de données et recherche"""

    def __init__(self, db_path: str = "data/knowledge_db.json",
                 index_dir: str = "index/search_index"):
        self.db = KnowledgeDatabase(db_path)
        self.search_engine = SearchEngine(index_dir)
        self._sync_index()

    def _sync_index(self):
        """Synchronise l'index avec la base de données"""
        items = self.db.get_all()
        if items:
            self.search_engine.index_batch(items)

    def add_knowledge(self, title: str, content: str, category: str,
                     tags: List[str], author: str, source: str = "manual") -> bool:
        """Ajoute une nouvelle connaissance"""
        from database import create_knowledge_item

        item = create_knowledge_item(title, content, category, tags, author, source)
        if self.db.add(item):
            self.search_engine.index_item(item)
            return True
        return False

    def update_knowledge(self, item_id: str, title: str = None,
                       content: str = None, category: str = None,
                       tags: List[str] = None) -> bool:
        """Met à jour une connaissance existante"""
        item = self.db.get(item_id)
        if not item:
            return False

        if title:
            item.title = title
        if content:
            item.content = content
        if category:
            item.category = category
        if tags:
            item.tags = tags

        if self.db.update(item):
            self.search_engine.index_item(item)
            return True
        return False

    def delete_knowledge(self, item_id: str) -> bool:
        """Supprime une connaissance"""
        if self.db.delete(item_id):
            self.search_engine.delete_item(item_id)
            return True
        return False

    def search_knowledge(self, query: str, limit: int = 20,
                        categories: List[str] = None,
                        tags: List[str] = None) -> List[Dict]:
        """Recherche dans les connaissances"""
        return self.search_engine.search(query, limit, categories, tags)

    def get_knowledge(self, item_id: str) -> Optional[Dict]:
        """Récupère une connaissance par ID"""
        item = self.db.get(item_id)
        if item:
            return item.to_dict()
        return None

    def get_all_knowledge(self) -> List[Dict]:
        """Récupère toutes les connaissances"""
        return [item.to_dict() for item in self.db.get_all()]

    def get_categories(self) -> List[str]:
        """Récupère toutes les catégories"""
        return self.db.get_categories()

    def get_tags(self) -> List[str]:
        """Récupère tous les tags"""
        return self.db.get_all_tags()

    def get_stats(self) -> Dict:
        """Statistiques complètes"""
        db_stats = self.db.get_stats()
        index_stats = self.search_engine.get_index_stats()
        return {**db_stats, **index_stats}