#!/usr/bin/env python3
"""
Simple RAG-Anything Test Script
This script demonstrates basic functionality of RAG-Anything
"""

import asyncio
import os
from pathlib import Path
from functools import partial

# Check if packages are available
try:
    from raganything import RAGAnything, RAGAnythingConfig
    from lightrag.llm.ollama import ollama_model_complete, ollama_embedding
    from lightrag.utils import EmbeddingFunc
    HAS_RAGANYTHING = True
except ImportError as e:\n    print(f"Import error: {e}")
    HAS_RAGANYTHING = False

async def test_basic_functionality():
    """Test basic RAG-Anything setup and functionality"""
    
    print("=" * 60)
    print("RAG-Anything Basic Test")
    print("=" * 60)
    
    # Create necessary directories
    working_dir = Path("./rag_storage")
    input_dir = Path("./inputs")
    output_dir = Path("./output")
    
    for directory in [working_dir, input_dir, output_dir]:
        directory.mkdir(exist_ok=True)
        print(f"✓ Directory created/verified: {directory}")
    
    # Check if parser is installed
    print("\\nChecking MinerU installation...")
    try:
        import mineru
        print(f"✓ MinerU version: {mineru.__version__}")
    except ImportError:
        print("✗ MinerU not found - parser features may be limited")
    
    # Create RAGAnything configuration
    print("\\nInitializing RAG-Anything configuration...")
    config = RAGAnythingConfig(
        working_dir=str(working_dir),
        parser="mineru",
        parse_method="auto",
        enable_image_processing=True,
        enable_table_processing=True,
        enable_equation_processing=True,
    )
    
    # Initialize LLM and embedding functions
    print("Setting up Ollama LLM functions...")
    llm_model_func = partial(
        ollama_model_complete,
        host="http://localhost:11434",
        model="llama3.2:latest",
        options={"temperature": 0}
    )
    
    embedding_func = EmbeddingFunc(
        embedding_dim=1024,
        max_token_size=8192,
        func=lambda texts: ollama_embedding(
            texts,
            embed_model="bge-m3:latest",
            host="http://localhost:11434"
        )
    )
    
    # Initialize RAGAnything
    print("Initializing RAG-Anything instance...")
    rag = RAGAnything(
        config=config,
        llm_model_func=llm_model_func,
        embedding_func=embedding_func
    )
    
    print(f"✓ RAG-Anything initialized successfully!")
    print(f"  Working directory: {config.working_dir}")
    print(f"  Parser: {config.parser}")
    print(f"  Image processing: {config.enable_image_processing}")
    print(f"  Table processing: {config.enable_table_processing}")
    print(f"  Equation processing: {config.enable_equation_processing}")
    
    # Create a simple test document
    print("\\nCreating test document...")
    test_doc_path = input_dir / "test_document.txt"
    test_content = """
# RAG-Anything Test Document

## Introduction
This is a test document for RAG-Anything, a comprehensive multimodal RAG framework.

## Key Features
- **Multimodal Processing**: Handles text, images, tables, and equations
- **Knowledge Graph**: Builds relationships between entities
- **Adaptive Retrieval**: Intelligent hybrid search capabilities

## Technical Details
RAG-Anything is built on top of LightRAG and extends it with:
1. Advanced document parsing with MinerU
2. Specialized content processors
3. Cross-modal understanding

## Sample Data
| Feature | Status |
|---------|--------|
| Text Processing | ✓ |
| Image Analysis | ✓ |
| Table Extraction | ✓ |

The system supports multiple file formats including PDF, Office documents, and images.
"""
    
    with open(test_doc_path, 'w') as f:\n        f.write(test_content)\n    \n    print(f"✓ Test document created: {test_doc_path}")
    
    # Test document insertion
    print("\\nTesting document insertion...")
    try:
        # Insert the test document
        await rag.ainsert(str(test_doc_path))
        print(f"✓ Document inserted successfully!")
    except Exception as e:\n        print(f"✗ Error inserting document: {e}")
        print("Note: This might fail if Ollama models are not available")
    
    # Test query functionality
    print("\\nTesting query functionality...")
    test_queries = [
        "What are the key features of RAG-Anything?",
        "What file formats does the system support?",
    ]
    
    for query in test_queries:
        print(f"\\nQuery: {query}")
        try:
            result = await rag.aquery(query, param={"mode": "hybrid"})
            print(f"Answer: {result}")
        except Exception as e:\n            print(f"✗ Error querying: {e}")
            print("Note: This requires Ollama to be running with the specified models")
    
    print("\\n" + "=" * 60)
    print("Test completed!")
    print("=" * 60)
    
    return rag

def check_ollama_availability():
    """Check if Ollama is running and has required models"""
    import requests
    
    print("\\nChecking Ollama availability...")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get("models", [])
            model_names = [m["name"] for m in models]
            print(f"✓ Ollama is running")
            print(f"  Available models: {', '.join(model_names)}")
            
            required_models = ["llama3.2:latest", "bge-m3:latest"]
            missing_models = [m for m in required_models if m not in model_names]
            
            if missing_models:
                print(f"\\n⚠ Missing required models: {', '.join(missing_models)}")
                print("  Install with: ollama pull <model-name>")
                return False
            else:
                print("✓ All required models are available")
                return True
        else:
            print("✗ Ollama is not responding correctly")
            return False
    except Exception as e:\n        print(f"✗ Ollama is not running: {e}")
        print("  Start with: ollama serve")
        return False

if __name__ == "__main__":
    if not HAS_RAGANYTHING:
        print("\\nERROR: RAG-Anything not properly installed")
        print("Install with: pip install -e \".[all]\"")
        exit(1)
    
    print("RAG-Anything Test Script")
    print("=" * 60)
    
    # Check prerequisites
    ollama_available = check_ollama_availability()
    
    if not ollama_available:
        print("\\n⚠ Ollama is not available. The test will demonstrate initialization")
        print("  but may fail during actual document processing and querying.")
        response = input("\\nContinue anyway? (y/n): ")
        if response.lower() != 'y':
            print("Test cancelled.")
            exit(0)
    
    # Run the test
    asyncio.run(test_basic_functionality())
