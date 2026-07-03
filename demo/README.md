# RAG-Anything Demo and Test Suite

This directory contains test scripts and examples for running RAG-Anything.

## Quick Start

### 1. Setup Environment

```bash
# Navigate to the RAG-Anything directory
cd RAG-Anything

# Activate virtual environment
source venv/bin/activate

# Copy configuration template
cp demo/config.template .env
# Edit .env with your API keys and settings
```

### 2. Install Ollama (for local testing)

```bash
# macOS
brew install ollama

# Start Ollama service
ollama serve

# Pull required models (in another terminal)
ollama pull llama3.2:latest
ollama pull bge-m3:latest

# Optional: pull vision model for multimodal content
ollama pull llama3.2-vision:latest
```

### 3. Run Basic Test

```bash
# Make sure you're in the RAG-Anything directory with venv activated
python demo/test_raganything.py
```

## What the Test Does

The `test_raganything.py` script:

1. **Checks Prerequisites**
   - Verifies MinerU installation
   - Checks if Ollama is running
   - Validates required models are available

2. **Initializes RAG-Anything**
   - Creates necessary directories (inputs, output, rag_storage)
   - Sets up configuration with multimodal processing enabled
   - Initializes LLM and embedding functions

3. **Creates Test Document**
   - Generates a sample markdown document with:
     - Text content
     - Tables
     - Technical information about RAG-Anything

4. **Tests Document Processing**
   - Inserts the test document into the RAG system
   - Builds knowledge graph from content
   - Processes multimodal elements

5. **Tests Query Functionality**
   - Runs sample queries against the indexed content
   - Demonstrates hybrid retrieval (keyword + semantic search)
   - Shows how answers are generated from the knowledge base

## Expected Output

When successful, you'll see:

```
RAG-Anything Basic Test
============================================================
✓ Directory created/verified: rag_storage
✓ Directory created/verified: inputs
✓ Directory created/verified: output

Checking MinerU installation...
✓ MinerU version: X.X.X

Setting up Ollama LLM functions...
✓ Ollama is running
  Available models: llama3.2:latest, bge-m3:latest

✓ RAG-Anything initialized successfully!
  Working directory: ./rag_storage
  Parser: mineru
  Image processing: True
  Table processing: True
  Equation processing: True

✓ Test document created: inputs/test_document.txt
✓ Document inserted successfully!

Query: What are the key features of RAG-Anything?
Answer: [Generated response based on the document content]

Query: What file formats does the system support?
Answer: [Generated response about supported formats]
============================================================
Test completed!
============================================================
```

## Testing with Your Own Documents

### Text Documents

```python
from demo.test_raganything import test_basic_functionality
import asyncio

async def test_custom_doc():
    rag = await test_basic_functionality()
    
    # Add your own document
    await rag.ainsert("path/to/your/document.pdf")
    
    # Query it
    result = await rag.aquery("Your question here", param={"mode": "hybrid"})
    print(result)

asyncio.run(test_custom_doc())
```

### Multimodal Documents (PDFs with images/tables)

Just place PDFs in the `inputs/` directory and run:

```python
import asyncio
from pathlib import Path
from demo.test_raganything import test_basic_functionality

async def batch_process():
    rag = await test_basic_functionality()
    
    # Process all PDFs in inputs directory
    for pdf in Path("inputs").glob("*.pdf"):
        print(f"Processing {pdf}...")
        await rag.ainsert(str(pdf))
    
    # Query across all documents
    result = await rag.aquery(
        "What are the main topics across these documents?",
        param={"mode": "hybrid"}
    )
    print(result)

asyncio.run(batch_process())
```

## Configuration Options

### Parser Options

- `mineru` - Best for complex PDFs with tables, equations, images
- `docling` - Alternative parser (install separately)
- `paddleocr` - Best for scanned documents with OCR needs

### Parse Methods

- `auto` - Automatic detection of best method
- `ocr` - Force OCR for scanned documents
- `txt` - Text extraction only (faster, simpler)

### Processing Toggles

```python
config = RAGAnythingConfig(
    enable_image_processing=True,   # Process and analyze images
    enable_table_processing=True,   # Extract and understand tables
    enable_equation_processing=True # Parse mathematical equations
)
```

## Troubleshooting

### "Ollama is not running"

Start Ollama:
```bash
ollama serve
```

### "Missing required models"

Pull the models:
```bash
ollama pull llama3.2:latest
ollama pull bge-m3:latest
```

### "MinerU not found"

Reinstall with extras:
```bash
pip install -e ".[all]"
```

### "Out of memory" during processing

Reduce concurrent processing:
```
MAX_CONCURRENT_FILES=1
```

Reduce embedding batch size:
```
EMBEDDING_BATCH_NUM=16
```

## Using AWS Bedrock (Claude)

For production use with AWS Bedrock Claude models:

1. Set up AWS credentials
2. Modify the test script to use Bedrock:

```python
from functools import partial
import boto3

def bedrock_complete(prompt, **kwargs):
    client = boto3.client('bedrock-runtime', region_name='us-west-2')
    response = client.invoke_model(
        modelId='anthropic.claude-sonnet-4-v1',
        body=json.dumps({
            'anthropic_version': 'bedrock-2023-05-31',
            'messages': [{'role': 'user', 'content': prompt}],
            'max_tokens': kwargs.get('max_tokens', 4096),
            'temperature': kwargs.get('temperature', 0)
        })
    )
    return json.loads(response['body'].read())['content'][0]['text']

llm_model_func = partial(bedrock_complete)
```

## Performance Tips

1. **For large document batches**: Use `MAX_CONCURRENT_FILES=1` to avoid memory issues
2. **For faster queries**: Set `mode="local"` in query params for local-only search
3. **For better accuracy**: Use `mode="global"` for comprehensive global search
4. **For balanced results**: Use `mode="hybrid"` (default) for both local and global

## Next Steps

- See `examples/` directory for more advanced usage patterns
- Check the main README for API documentation
- Explore different parsers and processing modes
- Try with your own documents!

## Support

For issues or questions:
- Original project: https://github.com/HKUDS/RAG-Anything
- Documentation: See main README.md
- Paper: https://arxiv.org/abs/2510.12323
