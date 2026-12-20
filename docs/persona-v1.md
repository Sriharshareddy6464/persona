# Persona — Customisable Production RAG Application

Status: ✅ V1 Released

Persona is a local Retrieval-Augmented Generation (RAG) application focused on production-oriented AI infrastructure patterns.

V1 establishes the complete RAG foundation:

PDF Upload
→ Extraction
→ Chunking
→ Embeddings
→ Vector Storage
→ Retrieval
→ Local LLM Generation

The system runs entirely local using Ollama and ChromaDB without external LLM APIs.

---

# Problem

Traditional document tools and resume analyzers are static.

Most systems:

- extract keywords
- generate ATS scores
- provide generic suggestions
- lack contextual understanding

Documents become passive files.

Users cannot naturally ask:

- What technologies are used?
- What skills are present?
- What projects exist?
- What information is relevant?

Information remains trapped inside PDFs.

Persona converts PDFs into searchable semantic knowledge using Retrieval-Augmented Generation.

Instead of reading documents manually:

Users ask questions.

The system retrieves relevant context and generates answers.

---

# V1 Goal

Build a deployable local RAG system emphasizing:

- backend architecture
- retrieval pipelines
- AI infrastructure concepts
- production thinking
- local deployment

Not:

- chatbot wrappers
- API-only demos
- static PDF readers

---

# Architecture

```text
PDF Upload
     ↓

FastAPI Upload API
     ↓

PDF Validation
     ↓

PDF Extraction
(PyMuPDF)

     ↓

Chunk Pipeline

     ↓

Embedding Generation
(nomic-embed-text)

     ↓

ChromaDB Vector Storage

     ↓

Semantic Retrieval

     ↓

Local LLM
(llama3 via Ollama)

     ↓

Response Generation
````

---

# Repository Structure

```text
persona/

src/

├── api/
│   ├── main.py
│   ├── upload.py
│   └── query.py
│
├── services/
│   ├── pdf_service.py
│   ├── chunk_service.py
│   ├── embedding_service.py
│   ├── retrieval_service.py
│   ├── vector_service.py
│   ├── llm_service.py
│   └── generation_service.py
│
├── uploads/
│
├── docs/
├── tests/
├── monitoring/
├── docker/

requirements.txt
README.md
```

---

# Tech Stack

| Layer           | Technology                |
| --------------- | ------------------------- |
| Backend         | FastAPI                   |
| Language        | Python                    |
| LLM Runtime     | Ollama                    |
| LLM             | llama3                    |
| Embedding Model | nomic-embed-text          |
| Vector DB       | ChromaDB                  |
| PDF Processing  | PyMuPDF                   |
| AI Pipeline     | RAG                       |
| Storage         | Persistent Chroma Storage |

---

# V1 Features

Implemented:

✓ PDF Upload Endpoint

✓ PDF Validation

✓ PDF Extraction

✓ Chunk Generation

✓ Embedding Generation

✓ Chroma Vector Storage

✓ Persistent Storage

✓ Semantic Retrieval

✓ Question Answering

✓ Local LLM Integration

✓ Swagger Testing

✓ Multi-document storage

✓ Retrieval filtering

---

# Complete V1 Walkthrough

## Step 1

User uploads PDF.

Endpoint:

```text
POST /upload
```

Example:

Resume.pdf

---

## Step 2

System validates:

Checks:

```python
if not file.filename.endswith(".pdf")
```

Rejects:

* txt
* jpg
* png
* unsupported formats

Failure response:

```json
{
"success":false,
"message":"Only PDF files allowed"
}
```

---

## Step 3

System creates unique filename.

Example:

```text
20260519_224645_resume.pdf
```

Reason:

Prevent overwrite collisions.

---

## Step 4

PDF saved:

```text
uploads/
```

---

## Step 5

PyMuPDF extracts content.

Output:

```python
{
text:
pages:
characters:
}
```

---

## Step 6

Text enters chunk pipeline.

Chunking:

```python
chunk_size=500

overlap=50
```

Output:

```text
Chunk1
Chunk2
Chunk3
...
```

---

## Step 7

Embeddings generated.

Model:

```text
nomic-embed-text
```

Output:

```text
384 dimensions
```

Example:

```text
[-0.06,
0.03,
0.01...]
```

---

## Step 8

Vectors stored.

Storage:

```text
ChromaDB
```

Stored:

* embeddings
* metadata
* document chunks

---

## Step 9

Query endpoint receives question.

Endpoint:

```text
GET /query
```

Example:

```text
What cloud technologies are used?
```

---

## Step 10

Query embedding generated.

---

## Step 11

Semantic retrieval executed.

Returns:

Top K chunks

```python
k=5
```

---

## Step 12

Retrieved context injected:

Prompt:

```text
Context:
...

Question:
...

Answer:
```

---

## Step 13

Prompt sent:

```text
llama3
```

via:

```text
Ollama
```

---

## Step 14

Answer returned.

---

# Failures Encountered During Development

Real implementation problems encountered:

---

## Failure 1

Import mismatch

Error:

```python
ImportError:
cannot import generate_embeddings
```

Cause:

Refactored service names but imports not updated.

Fix:

Standardized service contracts.

---

## Failure 2

Module naming mistake

Created:

```text
llm.service.py
```

Expected:

```text
llm_service.py
```

Cause:

Python module naming conflict.

Fix:

Renamed file.

---

## Failure 3

Query endpoint retrieved wrong documents

Behavior:

Questions returned unrelated content.

Cause:

No metadata filtering.

Retrieval searched entire database.

Old flow:

```text
Query
 ↓
Search all vectors
 ↓
LLM
```

Fix:

Added metadata filtering.

New:

```python
where={
"filename":filename
}
```

---

## Failure 4

Hallucination

Behavior:

LLM invented answers.

Cause:

Weak prompt constraints.

Fix:

Prompt changed:

```text
Answer ONLY from context.

If information unavailable:

say:

Information not available
```

Result:

Less hallucination.

---

## Failure 5

Filename handling

Behavior:

Manual filename input required.

Problem:

Poor user experience.

Fix:

Added retrieval improvements.

---

## Failure 6

Ollama startup confusion

Error:

```text
port already in use
```

Cause:

Ollama already running.

Fix:

Verified:

```bash
ollama list
```

and:

```text
localhost:11434
```

---

# Testing Performed

Upload tests:

✓ Resume PDF

✓ Book PDF

✓ Large PDF

✓ Multiple documents

Query tests:

✓ skills

✓ cloud technologies

✓ projects

✓ retrieval relevance

Persistence tests:

✓ restart server

✓ reload vectors

✓ verify storage

---

# API Documentation

## Upload PDF

```text
POST /upload
```

Response:

```json
{
"success":true,
"pages":2,
"chunks":6,
"stored_vectors":6
}
```

---

## Query

```text
GET /query
```

Example:

```text
What skills exist?
```

Response:

```json
{
"query":"What skills exist?",
"answer":"..."
}
```

---

# Local Setup

Clone:

```bash
git clone <repo-url>
```

Move:

```bash
cd persona
```

Create venv:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Install:

```bash
pip install -r requirements.txt
```

Run Ollama:

```bash
ollama run llama3
```

Verify:

```text
localhost:11434
```

Run server:

```bash
python -m uvicorn src.api.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Current V1 Status

Stable:

✓ Upload pipeline

✓ Embedding generation

✓ Vector persistence

✓ Retrieval

✓ Local generation

Needs future work:

* session memory
* better ranking
* reranking
* hybrid retrieval
* Redis
* monitoring
* deployment

---

# Lessons Learned

Building RAG is not:

PDF
→ LLM

Real systems require:

PDF
→ extraction
→ chunking
→ embeddings
→ storage
→ retrieval
→ prompt construction
→ generation

Most failures came from:

* retrieval quality
* state handling
* service contracts
* metadata management

The LLM was rarely the problem.

---

# Version

Release:

```text
v1.0
```

Branch:

```text
main
```

Status:

Released

---

Building systems beyond static AI demos.

Toward deployable AI infrastructure.

```
```
