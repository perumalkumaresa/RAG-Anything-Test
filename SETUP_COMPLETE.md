# RAG-Anything Setup Complete ✅

## What Was Done

### 1. Project Setup
- ✅ Cloned RAG-Anything repository from HKUDS
- ✅ Created Python 3.13 virtual environment (required: Python >= 3.10, < 3.14)
- ✅ Installed all dependencies including:
  - `raganything` with all optional features
  - `mineru` (PDF/document parser with multimodal support)
  - `lightrag-hku` (underlying RAG framework)
  - `paddleocr`, `Pillow`, and other multimodal processing libraries

### 2. Git Repository
- ✅ Created new GitHub repository: **perumalkumaresa/RAG-Anything-Test**
- ✅ Pushed code to branch: `kumaresa-setup-demo`
- 🔗 Repository URL: https://github.com/perumalkumaresa/RAG-Anything-Test/tree/kumaresa-setup-demo

### 3. Configuration & Documentation
- ✅ Created configuration template (`demo/config.template`)
- ✅ Created comprehensive demo README (`demo/README.md`)
- ✅ Copied working examples from the original repository

## Project Structure

```
RAG-Anything/
├── venv/                    # Python virtual environment (Python 3.13)
├── demo/                    # Demo and test files
│   ├── README.md           # Comprehensive usage guide
│   ├── config.template      # Configuration template
│   ├── simple_test.py       # Basic setup test
│   ├── test_raganything.py  # Full functionality test
│   └── working_example.py   # Working example from repo
├── examples/                # Original repository examples
├── raganything/             # Main package source
├── .env                     # Your configuration (not in git)
├── requirements.txt         # Python dependencies
└── README.md                # Original project README
```

## Quick Start Guide

### Activate Environment
```bash
cd ~/.openclaw/workspace/RAG-Anything
source venv/bin/activate
```

### Configuration
Copy the config template and edit with your API keys:
```bash
cp demo/config.template .env
# Edit .env with your preferred editor
```

### Option 1: Local Testing with Ollama (Free)
```bash
# Install Ollama
brew install ollama

# Start Ollama service (in a separate terminal)
ollama serve

# Pull required models
ollama pull llama3.2:latest
ollama pull bge-m3:latest

# Optional: for vision/multimodal content
ollama pull llama3.2-vision:latest
```

### Option 2: Cloud APIs
Edit `.env` and configure:
- **OpenAI**: `LLM_BINDING=openai`, add your API key
- **AWS Bedrock**: Use custom boto3 implementation (see demo/README.md)

## What RAG-Anything Does

RAG-Anything is a **comprehensive multimodal RAG (Retrieval-Augmented Generation) framework** that:

1. **Parses Complex Documents**
   - PDFs with embedded images, tables, equations
   - Office documents (.doc, .docx, .ppt, .xls, etc.)
   - Images in various formats (BMP, TIFF, GIF, WebP, etc.)
   - Text files and markdown

2. **Extracts Multimodal Content**
   - 📄 Text and paragraphs
   - 🖼️ Images and diagrams
   - 📊 Tables and structured data
   - ➗ Mathematical equations

3. **Builds Knowledge Graphs**
   - Automatically extracts entities and relationships
   - Creates cross-modal connections
   - Preserves document hierarchy and context

4. **Intelligent Retrieval**
   - Hybrid search (keyword + semantic)
   - Cross-modal understanding
   - Context-aware answer generation

## Example Usage

### Process a Document
```python
import asyncio
from functools import partial
from raganything import RAGAnything, RAGAnythingConfig
from lightrag.llm.ollama import ollama_model_complete, ollama_embedding
from lightrag.utils import EmbeddingFunc

async def process_doc():
    # Configuration
    config = RAGAnythingConfig(
        working_dir="./rag_storage",
        parser="mineru",
        parse_method="auto",
        enable_image_processing=True,
        enable_table_processing=True,
        enable_equation_processing=True,
    )
    
    # Setup LLM functions (using Ollama)
    llm_func = partial(
        ollama_model_complete,
        host="http://localhost:11434",
        model="llama3.2:latest"
    )
    
    embed_func = EmbeddingFunc(
        embedding_dim=1024,
        max_token_size=8192,
        func=lambda texts: ollama_embedding(
            texts,
            embed_model="bge-m3:latest",
            host="http://localhost:11434"
        )
    )
    
    # Initialize RAG system
    rag = RAGAnything(
        config=config,
        llm_model_func=llm_func,
        embedding_func=embed_func
    )
    
    # Process documents
    await rag.ainsert("path/to/document.pdf")
    
    # Query the knowledge base
    result = await rag.aquery(
        "What are the main findings in this document?",
        param={"mode": "hybrid"}
    )
    print(result)

asyncio.run(process_doc())
```

### Batch Processing
```python
from pathlib import Path

async def batch_process():
    # ... setup as above ...
    
    # Process all PDFs in a directory
    for pdf_file in Path("./inputs").glob("*.pdf"):
        print(f"Processing {pdf_file}...")
        await rag.ainsert(str(pdf_file))
    
    # Query across all documents
    result = await rag.aquery(
        "Summarize the key themes across all documents",
        param={"mode": "global"}  # global search across all docs
    )
    print(result)
```

## Testing with Your Project

To test with a project repository:

1. **Place documents** in `./inputs/` directory
2. **Run the example**:
   ```bash
   python examples/raganything_example.py \\\n       ./inputs/your_document.pdf \\\n       --working_dir ./rag_storage \\\n       --output ./output \\\n       --parser mineru
   ```
3. **Query the knowledge base** (see demo scripts)

### For a Full Project Repository

If you want to analyze an entire project (like a GitHub repo):

```python
import os
from pathlib import Path

async def index_project(project_path):
    rag = # ... setup as above ...
    
    # Index all relevant files
    for ext in ['.py', '.md', '.txt', '.pdf', '.docx']:
        for file_path in Path(project_path).rglob(f'*{ext}'):
            if 'venv' not in str(file_path) and '.git' not in str(file_path):
                print(f"Indexing: {file_path}")
                await rag.ainsert(str(file_path))
    
    # Now you can ask questions about the entire project
    questions = [
        "What is the main purpose of this project?",
        "What are the key components and how do they interact?",
        "Are there any tables or diagrams showing architecture?",
        "What dependencies does this project use?"
    ]
    
    for q in questions:
        answer = await rag.aquery(q, param={"mode": "hybrid"})
        print(f"\\nQ: {q}")
        print(f"A: {answer}\\n")

# Run it
asyncio.run(index_project("path/to/your/project"))
```

## Performance Notes

- **First run**: Models download automatically (can be large, ~2-5GB)
- **Processing speed**: Depends on document complexity
  - Simple text: Fast (seconds)
  - Complex PDFs with images/tables: Slower (minutes)
- **Memory usage**: Can be high for large documents
  - Use `MAX_CONCURRENT_FILES=1` in `.env` to reduce memory usage
  - Process documents in batches if needed

## Troubleshooting

### Common Issues

1. **"Module not found"**: Make sure virtual environment is activated
   ```bash
   source venv/bin/activate
   ```

2. **"Ollama not running"**: Start Ollama service
   ```bash
   ollama serve  # in a separate terminal
   ```

3. **"Model not found"**: Pull required models
   ```bash
   ollama pull llama3.2
   ollama pull bge-m3
   ```

4. **Out of memory**: Reduce concurrent processing in `.env`:
   ```
   MAX_CONCURRENT_FILES=1
   EMBEDDING_BATCH_NUM=16
   ```

## Next Steps

1. ✅ **Done**: Project setup, dependencies, git repository
2. 🔄 **Optional**: Install and configure Ollama for local testing
3. 📝 **Next**: Try processing your first document
4. 🚀 **Advanced**: Build custom workflows for your use case

## Resources

- **Original Repository**: https://github.com/HKUDS/RAG-Anything
- **Your Repository**: https://github.com/perumalkumaresa/RAG-Anything-Test/tree/kumaresa-setup-demo
- **Paper**: [RAG-Anything: Multimodal RAG](https://arxiv.org/abs/2510.12323)
- **Demo Documentation**: `demo/README.md`
- **Examples**: See `examples/` directory

## What's Included in the Git Repository

- ✅ Demo scripts and examples
- ✅ Configuration template
- ✅ Comprehensive documentation
- ✅ Working examples from original repo
- ❌ Virtual environment (excluded via .gitignore)
- ❌ Model weights (too large, downloaded automatically)
- ❌ .env file with API keys (excluded for security)

---

**Status**: ✅ **Setup Complete and Pushed to GitHub**

The project is ready for testing. Install Ollama and pull the models to run local tests, or configure cloud API credentials in `.env` for production use.
