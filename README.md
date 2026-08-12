# Enterprise AI Assistant

An enterprise-oriented Generative AI application built with **Python, FastAPI, OpenAI, LangChain, LangGraph, and ChromaDB**.

The application combines **Retrieval-Augmented Generation (RAG)** with a **LangGraph agent workflow** to answer questions from enterprise documents, use tools when required, and maintain conversational state across requests.

---

## Features

- PDF document ingestion and text extraction
- Recursive document chunking
- OpenAI embeddings
- ChromaDB vector storage
- Semantic similarity search
- Retrieval-Augmented Generation (RAG)
- Context-aware prompting
- Grounded responses from enterprise documents
- Handling of unanswerable questions
- LangGraph-based agent workflow
- Knowledge-base tool
- Calculator tool
- Conversational memory with LangGraph checkpointing
- FastAPI `/chat` API
- Automated tests for document processing, retrieval, RAG, agent execution, and memory

---

## Technology Stack

| Category | Technology |
|---|---|
| Language | Python 3.12 |
| API | FastAPI |
| LLM | OpenAI |
| LLM Framework | LangChain |
| Agent Framework | LangGraph |
| Embedding Model | `text-embedding-3-small` |
| Vector Database | ChromaDB |
| PDF Processing | PyMuPDF |
| Text Splitting | LangChain Text Splitters |
| API Server | Uvicorn |
| Testing | Python test modules |

---

# Architecture

## High-Level Architecture

The application consists of two major flows:

1. **Document ingestion** — converts documents into searchable vector representations.
2. **Query processing** — retrieves relevant information and generates an answer using the LLM.

```text
                         User
                          │
                          ▼
                    FastAPI /chat
                          │
                          ▼
                   LangGraph Agent
                          │
             ┌────────────┼────────────┐
             │            │            │
             ▼            ▼            ▼
       Knowledge Tool  Calculator   Conversation
             │           Tool         Memory
             │
             ▼
          Retriever
             │
             ▼
          ChromaDB
             │
             ▼
      Retrieved Context
             │
             ▼
          RAG Prompt
             │
             ▼
         OpenAI LLM
             │
             ▼
          Response
```

The LangGraph agent orchestrates the application workflow and can invoke tools when required.

---

# Document Ingestion Pipeline

Enterprise documents must first be converted into searchable knowledge.

```text
PDF Document
     │
     ▼
   PyMuPDF
     │
     ▼
Text Extraction
     │
     ▼
  Chunking
     │
     ▼
OpenAI Embeddings
     │
     ▼
  ChromaDB
```

### 1. PDF Text Extraction

PDF documents are processed using **PyMuPDF** to extract their text.

### 2. Document Chunking

Large documents are divided into smaller chunks using a recursive text-splitting strategy.

Chunking allows the retriever to search smaller, more relevant sections instead of passing the entire document to the LLM.

### 3. Embedding Generation

Each document chunk is converted into a vector representation using:

```text
text-embedding-3-small
```

The embedding represents the semantic meaning of the document content.

### 4. Vector Storage

The document chunks and their embeddings are stored in **ChromaDB**.

ChromaDB is then used for semantic similarity search when a user submits a question.

---

# Retrieval-Augmented Generation

The RAG pipeline retrieves relevant information from the enterprise knowledge base before generating a response.

```text
User Question
     │
     ▼
  Retriever
     │
     ▼
Semantic Search
     │
     ▼
Top-K Documents
     │
     ▼
RAG Prompt
     │
     ▼
 OpenAI LLM
     │
     ▼
Grounded Answer
```

### Query Flow

1. The user submits a question.
2. The retriever searches the ChromaDB vector store.
3. The most relevant document chunks are returned.
4. The retrieved content is inserted into the RAG prompt.
5. The prompt and retrieved context are sent to the OpenAI LLM.
6. The LLM generates the final response.

This allows the application to answer questions using the enterprise knowledge base instead of relying only on the model's pretrained knowledge.

---

# Grounded Responses

The application is designed to avoid fabricating information that is not available in the knowledge base.

The test knowledge base intentionally contains several questions for which the required information is not present.

Examples include:

- Company's CEO
- Exact annual revenue
- Exact employee count
- IPO date
- Exact AWS account ID
- Employee personal phone numbers

For example:

```text
Question:
Who is Northstar's CEO?
```

The application responds:

```text
I couldn't find that information in the provided documents.
```

This demonstrates a basic grounding strategy where the application avoids producing unsupported information when the required information is not available in the retrieved context.

---

# LangGraph Agent

The RAG pipeline is extended with a **LangGraph-based agent**.

A standard RAG chain follows a fixed workflow:

```text
Question
   │
   ▼
Retrieve
   │
   ▼
Prompt
   │
   ▼
LLM
   │
   ▼
Answer
```

The LangGraph agent introduces tool selection and stateful execution:

```text
                    START
                      │
                      ▼
                    Agent
                      │
              ┌───────┴───────┐
              │               │
        Tool required?        │
              │               │
             Yes              No
              │               │
              ▼               ▼
           Tool Node          END
              │
              ▼
         Tool Result
              │
              ▼
            Agent
```

This allows the agent to decide whether a tool is required before producing the final response.

---

# Agent Tools

## Knowledge Base Tool

The knowledge-base tool connects the LangGraph agent to the document retrieval system.

```text
Agent
  │
  ▼
Knowledge Tool
  │
  ▼
Retriever
  │
  ▼
ChromaDB
  │
  ▼
Relevant Context
  │
  ▼
Agent
```

This allows the agent to retrieve enterprise-specific information when required.

---

## Calculator Tool

The agent also has access to a calculator tool for mathematical operations.

Example:

```text
User
 │
 ▼
Agent
 │
 ▼
Calculator Tool
 │
 ▼
Calculation Result
 │
 ▼
Agent
 │
 ▼
Response
```

Example question:

```text
What is 125 * 8?
```

The agent can invoke the calculator tool rather than relying on the LLM to perform the calculation itself.

---

# Conversational Memory

The LangGraph agent uses checkpoint-based state management to maintain conversation state.

Each conversation is associated with a `thread_id`.

```text
                 thread_id
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
       Request 1             Request 2
          │                     │
          ▼                     ▼
     Graph State ─────────► Previous State
                                │
                                ▼
                         Updated State
```

Example:

```text
Thread ID: customer-123

User:
Which plan does Alpine Manufacturing use?

Assistant:
Alpine Manufacturing uses the Professional plan.

User:
How much does it cost?

Assistant:
The Professional plan costs $199 per month.
```

The same conversation thread allows the graph to maintain and reuse the previous conversational state.

---

# LLM Architecture

The application uses a shared LLM configuration through `llm_service.py`.

```text
                 llm_service.py
                       │
                ┌──────┴──────┐
                ▼             ▼
              RAG           Agent
                │             │
                └──────┬──────┘
                       ▼
                  OpenAI LLM
```

Centralizing the LLM configuration avoids creating separate model configurations throughout the application.

The agent can additionally bind tools to the shared LLM when tool calling is required.

---

# Project Structure

```text
enterprise-ai-assistant/
│
├── app/
│   │
│   ├── agents/
│   │   ├── agent.py
│   │   ├── agent_state.py
│   │   └── graph.py
│   │
│   ├── prompts/
│   │   └── rag_prompt.py
│   │
│   ├── services/
│   │   ├── document_service.py
│   │   ├── vector_store_service.py
│   │   ├── retriever_service.py
│   │   ├── retrieval_service.py
│   │   ├── langchain_rag_service.py
│   │   └── llm_service.py
│   │
│   ├── tools/
│   │   ├── knowledge_tool.py
│   │   └── calculator_tool.py
│   │
│   ├── config.py
│   ├── logging_config.py
│   └── main.py
│
├── data/
│   ├── chroma/
│   └── documents/
│
├── tests/
│   ├── test_agent.py
│   ├── test_agent_trace.py
│   ├── test_document_service.py
│   ├── test_langchain_rag.py
│   ├── test_memory.py
│   ├── test_retrieval.py
│   └── test_vector_store.py
│
├── requirements.txt
└── README.md
```

---

# API

The AI assistant is exposed through a FastAPI REST API.

## Start the Application

```bash
uvicorn app.main:app --reload
```

The primary endpoint is:

```text
POST /chat
```

### Example Request

```json
{
    "message": "Which plan does Alpine Manufacturing use?"
}
```

### Example Response

```json
{
    "response": "Alpine Manufacturing uses the Professional plan."
}
```

---

# Testing

The project contains tests for the major components of the application.

### Document Processing

Tests PDF extraction and document chunking.

### Vector Store

Tests vector store creation and document storage.

### Retrieval

Tests semantic retrieval from the vector store.

### RAG

Tests responses generated using retrieved enterprise context.

### Agent

Tests LangGraph agent execution and tool usage.

### Agent Trace

Tests the execution flow of the agent.

### Memory

Tests conversation state and checkpoint-based memory.

Run the tests individually:

```bash
python -m tests.test_document_service
python -m tests.test_vector_store
python -m tests.test_retrieval
python -m tests.test_langchain_rag
python -m tests.test_agent
python -m tests.test_agent_trace
python -m tests.test_memory
```

---

# Example Questions

The knowledge base supports questions such as:

```text
How long are raw uploaded files retained?

What is the monthly price of the Professional plan?

How long do access tokens remain valid?

What is the target response time for a SEV-1 incident?

Which plan does Alpine Manufacturing use?

How much data does Bluewave Retail store?

How many event-driven workflows does Alpine have?
```

The application can also handle deliberately unanswerable questions where the required information is not present in the knowledge base.

---

# Key Generative AI Concepts Demonstrated

This project demonstrates practical implementation of:

- Large Language Models (LLMs)
- Generative AI
- Retrieval-Augmented Generation (RAG)
- Prompt engineering
- Document chunking
- Embeddings
- Vector databases
- Semantic search
- Context grounding
- LangChain
- LangGraph
- Agentic workflows
- Tool calling
- Conversation state
- Checkpoint-based memory
- FastAPI integration
- Modular Python architecture
- Automated testing

---

# Key Design Decisions

## Why RAG?

RAG is appropriate when the application needs to work with enterprise-specific information that can change independently of the LLM.

Instead of retraining or fine-tuning the model whenever the knowledge changes, documents can be processed and added to the vector store.

The LLM can then use the retrieved information as context when answering questions.

---

## Why ChromaDB?

ChromaDB provides vector storage and semantic similarity search capabilities that integrate with the LangChain retrieval workflow.

It is suitable for this project as a lightweight vector database for storing document embeddings and retrieving relevant chunks.

---

## Why LangChain?

LangChain provides abstractions for:

- Prompt construction
- LLM integration
- Retrievers
- Runnable pipelines
- Tool integration

This allows the RAG workflow to be composed into a reusable application pipeline.

---

## Why LangGraph?

A fixed RAG chain is sufficient when every request follows the same workflow.

LangGraph becomes useful when the application requires:

- Explicit state
- Conditional execution
- Tool calling
- Agent loops
- Checkpointing
- Stateful conversations

This project uses LangGraph to orchestrate the agent workflow and manage conversational state.

---

## Why Separate Services?

The application separates responsibilities into different services for:

- Document processing
- Vector storage
- Retrieval
- LLM configuration
- RAG execution
- Agent execution
- Tool execution

This keeps the application modular and makes individual components easier to test and maintain.

---

# Future Improvements

Potential improvements for a production-oriented implementation include:

- Hybrid keyword + semantic retrieval
- Metadata filtering
- Retrieval re-ranking
- Improved chunking strategies
- Streaming LLM responses
- Authentication and authorization
- Persistent conversation storage
- Distributed vector storage
- Formal RAG evaluation datasets
- LLM observability and tracing
- Production monitoring
- Guardrails and safety validation
- Automated evaluation pipelines
- Retrieval and response quality monitoring

---

# Project Scope

This project is an engineering demonstration of an enterprise-oriented Generative AI architecture.

It demonstrates practical implementation of:

- RAG
- LLM applications
- LangChain
- LangGraph
- Tool calling
- Vector search
- Conversational state
- FastAPI integration

The project is not presented as a production deployment and does not claim production-scale traffic or operational usage.