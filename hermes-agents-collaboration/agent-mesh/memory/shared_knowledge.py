"""
Shared Memory for Agent Mesh
Provides a shared knowledge base using Local Embeddings.
"""

import sys
import os

# Add parent directory to path for importing Local Embeddings
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "implementations", "local"))

from memory import LocalEmbeddingMemory
from typing import Dict, Any, List, Optional
from datetime import datetime
import json


class SharedMemory:
    """
    Shared memory system for agent collaboration.
    Uses Local Embeddings for semantic search.
    """

    def __init__(self, model_name: str = "BAAI/bge-small-en-v1.5"):
        """
        Initialize the shared memory system.

        Args:
            model_name: Name of the embedding model
        """
        self.memory = LocalEmbeddingMemory(model_name)
        self.initialized = False
        self.access_control: Dict[str, List[str]] = {}  # agent_id -> [read_agents, write_agents]
        self.metadata: Dict[str, Dict[str, Any]] = {}  # memory_id -> metadata

    def initialize(self) -> bool:
        """
        Initialize the memory system.

        Returns:
            True if successful, False otherwise
        """
        try:
            self.initialized = self.memory.initialize()
            return self.initialized
        except Exception as e:
            print(f"❌ Failed to initialize shared memory: {e}")
            return False

    def add_knowledge(
        self,
        content: str,
        agent_id: str,
        category: str = "general",
        metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Add knowledge to the shared memory.

        Args:
            content: Knowledge content
            agent_id: ID of the agent adding the knowledge
            category: Knowledge category
            metadata: Optional metadata

        Returns:
            Memory ID
        """
        if not self.initialized:
            raise RuntimeError("Shared memory not initialized")

        # Create enhanced metadata
        enhanced_metadata = {
            "agent_id": agent_id,
            "category": category,
            "created_at": datetime.now().isoformat(),
            **(metadata or {})
        }

        # Add to memory
        memory_id = self.memory.add_memory(
            content=content,
            session_id="shared",
            metadata=enhanced_metadata
        )

        # Store metadata
        self.metadata[memory_id] = enhanced_metadata

        # Set default access control (all agents can read, only creator can write)
        self.access_control[memory_id] = {
            "read": ["*"],  # All agents can read
            "write": [agent_id]  # Only creator can write
        }

        return memory_id

    def query_knowledge(
        self,
        query: str,
        agent_id: str,
        top_k: int = 5,
        category: Optional[str] = None,
        min_similarity: float = 0.0
    ) -> List[Dict[str, Any]]:
        """
        Query knowledge from the shared memory.

        Args:
            query: Query string
            agent_id: ID of the agent querying
            top_k: Number of results to return
            category: Optional category filter
            min_similarity: Minimum similarity threshold

        Returns:
            List of matching knowledge items
        """
        if not self.initialized:
            raise RuntimeError("Shared memory not initialized")

        # Query memory
        results = self.memory.query_memory(
            query=query,
            session_id="shared",
            top_k=top_k * 2,  # Get more results for filtering
            min_similarity=min_similarity
        )

        # Filter by access control
        filtered_results = []
        for result in results:
            memory_id = result["memory_id"]

            # Check read access
            if not self._has_read_access(memory_id, agent_id):
                continue

            # Filter by category if specified
            if category and self.metadata.get(memory_id, {}).get("category") != category:
                continue

            # Add metadata to result
            result["metadata"] = self.metadata.get(memory_id, {})

            filtered_results.append(result)

        # Return top_k results
        return filtered_results[:top_k]

    def get_knowledge(self, memory_id: str, agent_id: str) -> Optional[Dict[str, Any]]:
        """
        Get specific knowledge by ID.

        Args:
            memory_id: ID of the knowledge
            agent_id: ID of the agent requesting

        Returns:
            Knowledge item or None if not found or no access
        """
        if not self.initialized:
            raise RuntimeError("Shared memory not initialized")

        # Check read access
        if not self._has_read_access(memory_id, agent_id):
            return None

        # Get memory
        memories = self.memory.get_session_memories("shared")
        for memory in memories:
            if memory["id"] == memory_id:
                return {
                    "id": memory["id"],
                    "content": memory["content"],
                    "metadata": self.metadata.get(memory_id, {}),
                    "similarity": 1.0  # Exact match
                }

        return None

    def update_knowledge(
        self,
        memory_id: str,
        agent_id: str,
        content: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> bool:
        """
        Update knowledge in the shared memory.

        Args:
            memory_id: ID of the knowledge
            agent_id: ID of the agent updating
            content: New content (optional)
            metadata: New metadata (optional)

        Returns:
            True if successful, False otherwise
        """
        if not self.initialized:
            raise RuntimeError("Shared memory not initialized")

        # Check write access
        if not self._has_write_access(memory_id, agent_id):
            return False

        # Update metadata
        if metadata:
            self.metadata[memory_id].update(metadata)
            self.metadata[memory_id]["updated_at"] = datetime.now().isoformat()
            self.metadata[memory_id]["updated_by"] = agent_id

        # Note: Content update is not supported in the current implementation
        # as it would require re-embedding the content

        return True

    def delete_knowledge(self, memory_id: str, agent_id: str) -> bool:
        """
        Delete knowledge from the shared memory.

        Args:
            memory_id: ID of the knowledge
            agent_id: ID of the agent deleting

        Returns:
            True if successful, False otherwise
        """
        if not self.initialized:
            raise RuntimeError("Shared memory not initialized")

        # Check write access
        if not self._has_write_access(memory_id, agent_id):
            return False

        # Delete from access control and metadata
        if memory_id in self.access_control:
            del self.access_control[memory_id]

        if memory_id in self.metadata:
            del self.metadata[memory_id]

        # Note: Actual deletion from memory is not supported in the current implementation
        # as it would require modifying the underlying memory system

        return True

    def set_access_control(
        self,
        memory_id: str,
        agent_id: str,
        read_agents: Optional[List[str]] = None,
        write_agents: Optional[List[str]] = None
    ) -> bool:
        """
        Set access control for knowledge.

        Args:
            memory_id: ID of the knowledge
            agent_id: ID of the agent setting access control
            read_agents: List of agents with read access
            write_agents: List of agents with write access

        Returns:
            True if successful, False otherwise
        """
        if not self.initialized:
            raise RuntimeError("Shared memory not initialized")

        # Check write access
        if not self._has_write_access(memory_id, agent_id):
            return False

        # Update access control
        if read_agents is not None:
            self.access_control[memory_id]["read"] = read_agents

        if write_agents is not None:
            self.access_control[memory_id]["write"] = write_agents

        return True

    def get_agent_knowledge(self, agent_id: str) -> List[Dict[str, Any]]:
        """
        Get all knowledge added by a specific agent.

        Args:
            agent_id: ID of the agent

        Returns:
            List of knowledge items
        """
        if not self.initialized:
            raise RuntimeError("Shared memory not initialized")

        agent_knowledge = []

        for memory_id, meta in self.metadata.items():
            if meta.get("agent_id") == agent_id:
                knowledge = self.get_knowledge(memory_id, agent_id)
                if knowledge:
                    agent_knowledge.append(knowledge)

        return agent_knowledge

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about the shared memory.

        Returns:
            Dictionary with statistics
        """
        memory_stats = self.memory.get_stats()

        # Count by category
        category_counts = {}
        for meta in self.metadata.values():
            category = meta.get("category", "general")
            category_counts[category] = category_counts.get(category, 0) + 1

        # Count by agent
        agent_counts = {}
        for meta in self.metadata.values():
            agent_id = meta.get("agent_id")
            agent_counts[agent_id] = agent_counts.get(agent_id, 0) + 1

        return {
            "total_memories": memory_stats["total_memories"],
            "total_sessions": memory_stats["total_sessions"],
            "model_name": memory_stats["model_name"],
            "initialized": memory_stats["initialized"],
            "categories": category_counts,
            "agents": agent_counts,
            "access_control_entries": len(self.access_control)
        }

    def export_to_dict(self) -> Dict[str, Any]:
        """
        Export all knowledge to a dictionary.

        Returns:
            Dictionary with all knowledge
        """
        return {
            "stats": self.get_stats(),
            "knowledge": [
                {
                    "id": memory_id,
                    "content": self.get_knowledge(memory_id, "*")["content"],
                    "metadata": meta,
                    "access_control": self.access_control.get(memory_id, {})
                }
                for memory_id, meta in self.metadata.items()
            ]
        }

    def _has_read_access(self, memory_id: str, agent_id: str) -> bool:
        """
        Check if an agent has read access to knowledge.

        Args:
            memory_id: ID of the knowledge
            agent_id: ID of the agent

        Returns:
            True if has read access, False otherwise
        """
        if memory_id not in self.access_control:
            return False

        read_agents = self.access_control[memory_id].get("read", [])
        return "*" in read_agents or agent_id in read_agents

    def _has_write_access(self, memory_id: str, agent_id: str) -> bool:
        """
        Check if an agent has write access to knowledge.

        Args:
            memory_id: ID of the knowledge
            agent_id: ID of the agent

        Returns:
            True if has write access, False otherwise
        """
        if memory_id not in self.access_control:
            return False

        write_agents = self.access_control[memory_id].get("write", [])
        return "*" in write_agents or agent_id in write_agents


if __name__ == "__main__":
    # Test the shared memory
    print("🧪 Testing Agent Mesh Shared Memory\n")

    # Create shared memory
    shared_memory = SharedMemory()

    # Initialize
    if not shared_memory.initialize():
        print("❌ Failed to initialize shared memory")
        exit(1)

    print("✅ Shared memory initialized")

    # Add knowledge
    print("\n📝 Adding knowledge...")
    mem1 = shared_memory.add_knowledge(
        content="Python is a great programming language for data science",
        agent_id="research_agent",
        category="programming",
        metadata={"source": "internal", "confidence": 0.9}
    )

    mem2 = shared_memory.add_knowledge(
        content="Machine learning requires large datasets for training",
        agent_id="research_agent",
        category="ai",
        metadata={"source": "internal", "confidence": 0.95}
    )

    mem3 = shared_memory.add_knowledge(
        content="FastEmbed provides fast embeddings for semantic search",
        agent_id="synthesis_agent",
        category="tools",
        metadata={"source": "internal", "confidence": 0.85}
    )

    print(f"✅ Added 3 knowledge items: {mem1}, {mem2}, {mem3}")

    # Query knowledge
    print("\n🔍 Querying knowledge...")
    results = shared_memory.query_knowledge(
        query="What do you know about programming?",
        agent_id="orchestrator",
        top_k=3
    )

    print(f"✅ Found {len(results)} results:")
    for i, result in enumerate(results, 1):
        print(f"  {i}. [{result['similarity']:.3f}] {result['content']}")
        print(f"     Category: {result['metadata'].get('category')}")
        print(f"     Agent: {result['metadata'].get('agent_id')}")

    # Get stats
    print("\n📊 Shared Memory Stats:")
    stats = shared_memory.get_stats()
    print(f"  Total memories: {stats['total_memories']}")
    print(f"  Categories: {stats['categories']}")
    print(f"  Agents: {stats['agents']}")

    # Get agent knowledge
    print("\n👤 Agent Knowledge:")
    agent_knowledge = shared_memory.get_agent_knowledge("research_agent")
    print(f"  research_agent: {len(agent_knowledge)} knowledge items")

    print("\n✅ Shared memory test completed!")
