"""
Local Embedding Memory System (FastEmbed version)
A simple, offline memory system using FastEmbed and cosine similarity.
No API keys required - 100% local.
"""

import numpy as np
from typing import List, Dict, Any, Optional
import time
import json
from datetime import datetime


class LocalEmbeddingMemory:
    """
    Local embedding-based memory system using FastEmbed.
    Stores memories as embeddings and retrieves them using cosine similarity.
    """

    def __init__(self, model_name: str = "BAAI/bge-small-en-v1.5"):
        """
        Initialize the local memory system.

        Args:
            model_name: Name of the FastEmbed model to use
        """
        self.model_name = model_name
        self.model = None
        self.memories = []  # List of (embedding, content, session_id, metadata, timestamp)
        self.session_memories = {}  # session_id -> list of memory indices
        self._initialized = False

    def initialize(self) -> bool:
        """
        Initialize the embedding model.

        Returns:
            True if successful, False otherwise
        """
        try:
            from fastembed import TextEmbedding
            print(f"📦 Loading model: {self.model_name}")
            self.model = TextEmbedding(model_name=self.model_name)
            self._initialized = True
            print(f"✅ Model loaded successfully")
            return True
        except ImportError as e:
            print(f"❌ Failed to import fastembed: {e}")
            return False
        except Exception as e:
            print(f"❌ Failed to load model: {e}")
            return False

    def add_memory(
        self,
        content: str,
        session_id: str = "default",
        metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Add a memory to the system.

        Args:
            content: The content to store
            session_id: The session ID for this memory
            metadata: Optional metadata dictionary

        Returns:
            The memory ID
        """
        if not self._initialized:
            raise RuntimeError("Memory system not initialized. Call initialize() first.")

        # Generate embedding
        embedding = list(self.model.embed([content]))[0]

        # Store memory
        memory_id = f"mem_{len(self.memories)}"
        timestamp = datetime.now().isoformat()

        memory = {
            "id": memory_id,
            "embedding": embedding,
            "content": content,
            "session_id": session_id,
            "metadata": metadata or {},
            "timestamp": timestamp
        }

        self.memories.append(memory)

        # Track session memories
        if session_id not in self.session_memories:
            self.session_memories[session_id] = []
        self.session_memories[session_id].append(len(self.memories) - 1)

        return memory_id

    def query_memory(
        self,
        query: str,
        session_id: str = "default",
        top_k: int = 3,
        min_similarity: float = 0.0
    ) -> List[Dict[str, Any]]:
        """
        Query memories using semantic similarity.

        Args:
            query: The query string
            session_id: The session ID to search within
            top_k: Number of results to return
            min_similarity: Minimum similarity threshold

        Returns:
            List of matching memories with similarity scores
        """
        if not self._initialized:
            raise RuntimeError("Memory system not initialized. Call initialize() first.")

        # Get session memories
        session_indices = self.session_memories.get(session_id, [])
        if not session_indices:
            return []

        # Generate query embedding
        query_embedding = list(self.model.embed([query]))[0]

        # Calculate similarities using cosine similarity
        similarities = []
        for idx in session_indices:
            memory = self.memories[idx]

            # Calculate cosine similarity
            query_emb = np.array(query_embedding)
            mem_emb = np.array(memory["embedding"])

            # Normalize vectors
            query_norm = query_emb / (np.linalg.norm(query_emb) + 1e-8)
            mem_norm = mem_emb / (np.linalg.norm(mem_emb) + 1e-8)

            # Cosine similarity
            similarity = np.dot(query_norm, mem_norm)

            if similarity >= min_similarity:
                similarities.append({
                    "memory_id": memory["id"],
                    "content": memory["content"],
                    "similarity": float(similarity),
                    "metadata": memory["metadata"],
                    "timestamp": memory["timestamp"]
                })

        # Sort by similarity (descending)
        similarities.sort(key=lambda x: x["similarity"], reverse=True)

        # Return top_k results
        return similarities[:top_k]

    def get_session_memories(self, session_id: str) -> List[Dict[str, Any]]:
        """
        Get all memories for a specific session.

        Args:
            session_id: The session ID

        Returns:
            List of memories
        """
        session_indices = self.session_memories.get(session_id, [])
        return [self.memories[idx] for idx in session_indices]

    def clear_session(self, session_id: str) -> int:
        """
        Clear all memories for a specific session.

        Args:
            session_id: The session ID

        Returns:
            Number of memories cleared
        """
        count = len(self.session_memories.get(session_id, []))
        self.session_memories[session_id] = []
        return count

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about the memory system.

        Returns:
            Dictionary with statistics
        """
        return {
            "total_memories": len(self.memories),
            "total_sessions": len(self.session_memories),
            "model_name": self.model_name,
            "initialized": self._initialized
        }

    def export_to_dict(self) -> Dict[str, Any]:
        """
        Export all memories to a dictionary.

        Returns:
            Dictionary with all memories
        """
        return {
            "model_name": self.model_name,
            "memories": [
                {
                    "id": m["id"],
                    "content": m["content"],
                    "session_id": m["session_id"],
                    "metadata": m["metadata"],
                    "timestamp": m["timestamp"]
                }
                for m in self.memories
            ],
            "stats": self.get_stats()
        }


def main():
    """Test the local embedding memory system."""
    print("🧪 Testing Local Embedding Memory System (FastEmbed)\n")

    # Initialize
    memory = LocalEmbeddingMemory()
    if not memory.initialize():
        print("❌ Failed to initialize memory system")
        return

    # Add some memories
    print("\n📝 Adding memories...")
    memory.add_memory("I love programming in Python", session_id="user1")
    memory.add_memory("Python is great for data science", session_id="user1")
    memory.add_memory("I prefer JavaScript for web development", session_id="user1")
    memory.add_memory("Machine learning is fascinating", session_id="user1")

    # Query memories
    print("\n🔍 Query: 'What do you like about programming?'")
    results = memory.query_memory("What do you like about programming?", session_id="user1", top_k=3)
    for i, result in enumerate(results, 1):
        print(f"  {i}. [{result['similarity']:.3f}] {result['content']}")

    # Query with different session
    print("\n🔍 Query: 'Python' (session user2 - should be empty)")
    results = memory.query_memory("Python", session_id="user2", top_k=3)
    print(f"  Found {len(results)} results")

    # Get stats
    print("\n📊 Statistics:")
    stats = memory.get_stats()
    for key, value in stats.items():
        print(f"  {key}: {value}")

    print("\n✅ Test completed successfully!")


if __name__ == "__main__":
    main()
