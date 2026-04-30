# Local Embedding Memory System

A simple, offline memory system using FastEmbed and cosine similarity. No API keys required - 100% local.

## 🎯 Features

- ✅ **100% Local**: No API keys required
- ✅ **Semantic Search**: FastEmbed embeddings with cosine similarity
- ✅ **Multi-Session**: Support for multiple user sessions
- ✅ **Metadata**: Store additional information with memories
- ✅ **Fast**: ~9.4ms write time, ~16.8ms read time
- ✅ **Scalable**: Tested with 100+ memories

## 📦 Installation

```bash
pip install fastembed numpy
```

## 🚀 Quick Start

```python
from local.memory import LocalEmbeddingMemory

# Initialize
memory = LocalEmbeddingMemory()
memory.initialize()

# Add memories
memory.add_memory("I love programming in Python", session_id="user1")
memory.add_memory("Python is great for data science", session_id="user1")

# Query memories
results = memory.query_memory("What do you like about programming?", session_id="user1", top_k=3)

for result in results:
    print(f"[{result['similarity']:.3f}] {result['content']}")
```

## 📊 Benchmark Results

```
Framework: local-embeddings
Total writes: 100
Total reads: 20
Total errors: 0
Avg write time: 0.0094s
Avg read time: 0.0168s
Total time: 1.2773s

Memory Stats:
  total_memories: 100
  total_sessions: 5
  model_name: BAAI/bge-small-en-v1.5
  initialized: True
```

## 🔧 API Reference

### `LocalEmbeddingMemory`

#### `__init__(model_name: str = "BAAI/bge-small-en-v1.5")`
Initialize the memory system with a specific model.

#### `initialize() -> bool`
Initialize the embedding model. Returns `True` if successful.

#### `add_memory(content: str, session_id: str = "default", metadata: Dict[str, Any] = None) -> str`
Add a memory to the system. Returns the memory ID.

#### `query_memory(query: str, session_id: str = "default", top_k: int = 3, min_similarity: float = 0.0) -> List[Dict[str, Any]]`
Query memories using semantic similarity. Returns a list of matching memories.

#### `get_session_memories(session_id: str) -> List[Dict[str, Any]]`
Get all memories for a specific session.

#### `clear_session(session_id: str) -> int`
Clear all memories for a specific session. Returns the number of memories cleared.

#### `get_stats() -> Dict[str, Any]`
Get statistics about the memory system.

#### `export_to_dict() -> Dict[str, Any]`
Export all memories to a dictionary.

## 🧪 Testing

Run the benchmark:

```bash
python implementations/local/benchmark.py
```

Run the memory system test:

```bash
python implementations/local/memory.py
```

## 📈 Performance

| Metric | Value |
|--------|-------|
| Write Time | ~9.4ms |
| Read Time | ~16.8ms |
| Model | BAAI/bge-small-en-v1.5 |
| Embedding Size | 384 dimensions |
| Similarity Metric | Cosine Similarity |

## 🎯 Use Cases

- **AI Agents**: Store and retrieve contextual information
- **Chatbots**: Maintain conversation history
- **Knowledge Base**: Semantic search over documents
- **Personal Assistants**: Remember user preferences
- **Research**: Organize and retrieve research notes

## 🔍 How It Works

1. **Embedding Generation**: FastEmbed converts text to 384-dimensional vectors
2. **Storage**: Vectors are stored in memory with metadata
3. **Querying**: Query text is converted to embedding and compared using cosine similarity
4. **Retrieval**: Top-k most similar memories are returned

## 🆚 Comparison with mem0ai

| Feature | mem0ai | Local Embeddings |
|---------|--------|------------------|
| API Key Required | ❌ Yes | ✅ No |
| Local Mode | ⚠️ Limited | ✅ Full |
| Semantic Search | ✅ Yes | ✅ Yes |
| Multi-Session | ✅ Yes | ✅ Yes |
| Metadata | ✅ Yes | ✅ Yes |
| Performance | Unknown | ✅ Tested |
| Dependencies | OpenAI | FastEmbed |

## 📝 Notes

- The system uses FastEmbed for embeddings, which is 100% local
- Cosine similarity is used for semantic search
- Memories are stored in memory (not persistent)
- For production use, consider adding persistence (e.g., SQLite, JSON)

## 🚀 Future Improvements

- [ ] Add persistence (SQLite, JSON)
- [ ] Add vector database support (ChromaDB, FAISS)
- [ ] Add more embedding models
- [ ] Add caching for faster queries
- [ ] Add batch operations
- [ ] Add memory expiration

## 📄 License

MIT License

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Contact

For questions or issues, please open an issue on GitHub.
