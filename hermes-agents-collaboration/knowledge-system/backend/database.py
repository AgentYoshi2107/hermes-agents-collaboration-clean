"""
Système de Gestion de Connaissances pour Agents Hermes
Base de données et modèles de données
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass
class KnowledgeItem:
    """Représente un élément de connaissance"""
    id: str
    title: str
    content: str
    category: str
    tags: List[str]
    author: str
    created_at: str
    updated_at: str
    source: str = "manual"
    metadata: Dict = None

    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}

    def to_dict(self) -> Dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict) -> 'KnowledgeItem':
        return cls(**data)


class KnowledgeDatabase:
    """Base de données pour stocker les connaissances"""

    def __init__(self, db_path: str = "data/knowledge_db.json"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.items: Dict[str, KnowledgeItem] = {}
        self._load()

    def _load(self):
        """Charge les données depuis le fichier"""
        if self.db_path.exists():
            try:
                with open(self.db_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    for item_data in data.get('items', []):
                        item = KnowledgeItem.from_dict(item_data)
                        self.items[item.id] = item
            except Exception as e:
                print(f"Erreur lors du chargement: {e}")

    def _save(self):
        """Sauvegarde les données dans le fichier"""
        data = {
            'items': [item.to_dict() for item in self.items.values()],
            'last_updated': datetime.now().isoformat()
        }
        with open(self.db_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add(self, item: KnowledgeItem) -> bool:
        """Ajoute un nouvel élément"""
        if item.id in self.items:
            return False
        self.items[item.id] = item
        self._save()
        return True

    def update(self, item: KnowledgeItem) -> bool:
        """Met à jour un élément existant"""
        if item.id not in self.items:
            return False
        item.updated_at = datetime.now().isoformat()
        self.items[item.id] = item
        self._save()
        return True

    def get(self, item_id: str) -> Optional[KnowledgeItem]:
        """Récupère un élément par ID"""
        return self.items.get(item_id)

    def get_all(self) -> List[KnowledgeItem]:
        """Récupère tous les éléments"""
        return list(self.items.values())

    def delete(self, item_id: str) -> bool:
        """Supprime un élément"""
        if item_id not in self.items:
            return False
        del self.items[item_id]
        self._save()
        return True

    def search_by_category(self, category: str) -> List[KnowledgeItem]:
        """Recherche par catégorie"""
        return [item for item in self.items.values() if item.category == category]

    def search_by_tags(self, tags: List[str]) -> List[KnowledgeItem]:
        """Recherche par tags"""
        results = []
        for item in self.items.values():
            if any(tag in item.tags for tag in tags):
                results.append(item)
        return results

    def get_categories(self) -> List[str]:
        """Récupère toutes les catégories uniques"""
        categories = set(item.category for item in self.items.values())
        return sorted(list(categories))

    def get_all_tags(self) -> List[str]:
        """Récupère tous les tags uniques"""
        tags = set()
        for item in self.items.values():
            tags.update(item.tags)
        return sorted(list(tags))

    def get_stats(self) -> Dict:
        """Statistiques de la base"""
        return {
            'total_items': len(self.items),
            'categories': len(self.get_categories()),
            'tags': len(self.get_all_tags()),
            'authors': len(set(item.author for item in self.items.values())),
            'last_updated': datetime.now().isoformat()
        }


def generate_id() -> str:
    """Génère un ID unique"""
    return f"know_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}"


def create_knowledge_item(title: str, content: str, category: str,
                          tags: List[str], author: str,
                          source: str = "manual") -> KnowledgeItem:
    """Crée un nouvel élément de connaissance"""
    return KnowledgeItem(
        id=generate_id(),
        title=title,
        content=content,
        category=category,
        tags=tags,
        author=author,
        created_at=datetime.now().isoformat(),
        updated_at=datetime.now().isoformat(),
        source=source
    )