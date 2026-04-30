"""
Benchmark for Local Embedding Memory System
Tests performance of the local embedding-based memory system.
"""

import sys
import os
import time
import json
from typing import List, Dict, Any
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "projects", "agent-memory-benchmark", "implementations"))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_benchmark import BaseBenchmark
from local.memory import LocalEmbeddingMemory


class LocalEmbeddingBenchmark(BaseBenchmark):
    """
    Benchmark for the local embedding memory system.
    """

    def __init__(self):
        super().__init__("local-embeddings")
        self.memory = None
        self.write_times = []
        self.read_times = []
        self.errors = []

    def setup(self) -> bool:
        """
        Setup the memory system.

        Returns:
            True if successful, False otherwise
        """
        try:
            print(f"🔧 Setting up {self.framework_name}...")

            # Initialize memory system
            self.memory = LocalEmbeddingMemory()
            if not self.memory.initialize():
                print(f"❌ Failed to initialize memory system")
                return False

            print(f"✅ Setup completed")
            return True

        except Exception as e:
            print(f"❌ Setup failed: {e}")
            self.errors.append(f"Setup: {str(e)}")
            return False

    def add_memory(self, content: str, session_id: str = "default", metadata: Dict[str, Any] = None) -> str:
        """
        Add a memory to the system.

        Args:
            content: The content to store
            session_id: The session ID
            metadata: Optional metadata

        Returns:
            The memory ID
        """
        try:
            start_time = time.time()

            memory_id = self.memory.add_memory(
                content=content,
                session_id=session_id,
                metadata=metadata
            )

            elapsed = time.time() - start_time
            self.write_times.append(elapsed)

            return memory_id

        except Exception as e:
            print(f"❌ Error adding memory: {e}")
            self.errors.append(f"Add memory: {str(e)}")
            raise

    def query_memory(self, query: str, session_id: str = "default", top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Query memories from the system.

        Args:
            query: The query string
            session_id: The session ID
            top_k: Number of results to return

        Returns:
            List of matching memories
        """
        try:
            start_time = time.time()

            results = self.memory.query_memory(
                query=query,
                session_id=session_id,
                top_k=top_k
            )

            elapsed = time.time() - start_time
            self.read_times.append(elapsed)

            return results

        except Exception as e:
            print(f"❌ Error querying memory: {e}")
            self.errors.append(f"Query memory: {str(e)}")
            raise

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about the memory system.

        Returns:
            Dictionary with statistics
        """
        return self.memory.get_stats()

    def run_benchmark(self, num_memories: int = 100) -> Dict[str, Any]:
        """
        Run the benchmark.

        Args:
            num_memories: Number of memories to add

        Returns:
            Dictionary with benchmark results
        """
        print(f"\n🚀 Running benchmark with {num_memories} memories...")

        # Setup
        if not self.setup():
            return self.get_results()

        # Add memories
        print(f"📝 Adding {num_memories} memories...")
        for i in range(num_memories):
            content = f"This is memory number {i} with some content about topic {i % 10}"
            session_id = f"session_{i % 5}"
            metadata = {"index": i, "topic": f"topic_{i % 10}"}

            try:
                self.add_memory(content, session_id, metadata)
            except Exception as e:
                print(f"❌ Failed to add memory {i}: {e}")
                continue

        # Query memories
        print(f"🔍 Querying memories...")
        for i in range(20):
            query = f"Tell me about topic {i % 10}"
            session_id = f"session_{i % 5}"

            try:
                results = self.query_memory(query, session_id, top_k=3)
                print(f"  Query {i+1}: Found {len(results)} results")
            except Exception as e:
                print(f"❌ Failed to query memory {i}: {e}")
                continue

        # Get results
        results = self.get_results()
        results["stats"] = self.get_stats()

        print(f"\n✅ Benchmark completed!")
        print(f"📊 Results:")
        print(f"  Total writes: {results['total_writes']}")
        print(f"  Total reads: {results['total_reads']}")
        print(f"  Total errors: {results['total_errors']}")
        print(f"  Avg write time: {results['avg_write_time']:.4f}s")
        print(f"  Avg read time: {results['avg_read_time']:.4f}s")
        print(f"  Total time: {results['total_time']:.4f}s")

        return results

    def get_results(self) -> Dict[str, Any]:
        """
        Get benchmark results.

        Returns:
            Dictionary with results
        """
        return {
            "framework": self.framework_name,
            "timestamp": datetime.now().isoformat(),
            "total_writes": len(self.write_times),
            "total_reads": len(self.read_times),
            "total_errors": len(self.errors),
            "avg_write_time": sum(self.write_times) / len(self.write_times) if self.write_times else 0,
            "avg_read_time": sum(self.read_times) / len(self.read_times) if self.read_times else 0,
            "total_time": sum(self.write_times) + sum(self.read_times),
            "errors": self.errors
        }


def main():
    """Run the benchmark."""
    print("🧪 Local Embedding Memory Benchmark\n")
    print("=" * 60)

    # Create benchmark
    benchmark = LocalEmbeddingBenchmark()

    # Run benchmark
    results = benchmark.run_benchmark(num_memories=100)

    # Save results
    output_file = "implementations/local/local_embeddings_metrics.json"
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\n💾 Results saved to: {output_file}")

    # Print summary
    print("\n" + "=" * 60)
    print("📊 BENCHMARK SUMMARY")
    print("=" * 60)
    print(f"Framework: {results['framework']}")
    print(f"Timestamp: {results['timestamp']}")
    print(f"Total writes: {results['total_writes']}")
    print(f"Total reads: {results['total_reads']}")
    print(f"Total errors: {results['total_errors']}")
    print(f"Avg write time: {results['avg_write_time']:.4f}s")
    print(f"Avg read time: {results['avg_read_time']:.4f}s")
    print(f"Total time: {results['total_time']:.4f}s")

    if results['stats']:
        print(f"\n📈 Memory Stats:")
        for key, value in results['stats'].items():
            print(f"  {key}: {value}")

    print("\n✅ Benchmark completed successfully!")


if __name__ == "__main__":
    main()
