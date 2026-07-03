#!/usr/bin/env python3
import asyncio
from pathlib import Path

print("=" * 60)
print("RAG-Anything Basic Setup Test")
print("=" * 60)

# Test imports
print("\nTesting imports...")
try:
    from raganything import RAGAnything, RAGAnythingConfig
    print("✓ raganything imported successfully")
except ImportError as e:\n    print(f"✗ Failed to import raganything: {e}")
    exit(1)

try:
    from lightrag.llm.ollama import ollama_model_complete, ollama_embedding
    print("✓ LightRAG Ollama imports successful")
except ImportError as e:\n    print(f"✗ Failed to import Ollama functions: {e}")

try:
    import mineru
    print(f"✓ MinerU version: {mineru.__version__}")
except ImportError:
    print("⚠ MinerU not found")

# Check directories
print("\nSetting up directories...")
for dir_name in ["./rag_storage", "./inputs", "./output"]:
    Path(dir_name).mkdir(exist_ok=True)
    print(f"✓ {dir_name}")

# Create test document
print("\nCreating test document...")
test_content = """
# Test Document

RAG-Anything is a multimodal RAG framework.

## Features
- Text processing
- Image analysis
- Table extraction

Supports PDF, Office, and image formats.
"""

test_file = Path("./inputs/test.txt")
test_file.write_text(test_content)
print(f"✓ Created: {test_file}")

print("\n" + "=" * 60)
print("Setup test completed successfully!")
print("=" * 60)
print("\nNext steps:")
print("1. Install Ollama: brew install ollama")
print("2. Start Ollama: ollama serve")
print("3. Pull models: ollama pull llama3.2 && ollama pull bge-m3")
print("4. See demo/README.md for full examples")
