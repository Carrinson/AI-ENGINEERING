# AI & Backend Engineer Roadmap — 24 Weeks
**Target: Job-ready by December 2026 | Focus: AI/ML Engineering, AI Agents, Backend**
**Stack: Python + Go | 4–6 hours/day**

---

## PHASE 1: Python Mastery + Go Foundations (Weeks 1–4)

---

### WEEK 1: Advanced Python + Async Patterns

- [ ] **Day 1 — Python Internals + Typing**
- Study: GIL basics, memory model overview, type hints
- Deliverable: Add type hints + `mypy` checks to an old script
- Resource: https://realpython.com/python-type-checking/

- [ ] **Day 2 — Pydantic v2**
- Study: Models, validators, parsing, error messages, Field constraints
- Deliverable: Build a schema for "AI JSON inputs" and validate 10 sample payloads (mix of valid and intentionally broken)
- Resource: https://docs.pydantic.dev/latest/

- [ ] **Day 3 — Asyncio Core**
- Study: Event loop, coroutines, tasks, `gather`
- Deliverable: Benchmark sync vs async (e.g., 50 HTTP requests)
- Resource: https://realpython.com/async-io-python/

- [ ] **Day 4 — Advanced Async Concurrency**
- Study: Semaphores, queues, retries, timeouts
- Deliverable: Worker-queue that processes 1000 jobs safely
- Resource: https://superfastpython.com/asyncio-concurrency-guide/

- [ ] **Day 5 — Functional Python**
- Study: Closures, decorators, generators
- Deliverable: Write a decorator that logs runtime + errors
- Resource: https://realpython.com/primer-on-python-decorators/

- [ ] **Day 6 — Project: Async News Aggregator**
- Build: Fetch 30–50 RSS/news pages concurrently
- Deliverable: CLI output + saved JSON file

- [ ] **Day 7 — Review + Go Introduction**
- Write: Short post "Why async matters for AI backends"
- Go: Install Go, read syntax basics, convert a Python "Hello World" and a dictionary into a Go struct
- Resource: https://gobyexample.com/

---

### WEEK 2: High-Performance FastAPI + Databases

- [ ] **Day 1 — FastAPI Design (DI, Middleware, Security)**
- Deliverable: Add API key auth + middleware logging
- Resource: https://fastapi.tiangolo.com/advanced/

- [ ] **Day 2 — PostgreSQL with SQLModel (Async)**
- Deliverable: CRUD for `tasks` table using async sessions
- Resource: https://sqlmodel.tiangolo.com/

- [ ] **Day 3 — Background Work for Inference**
- Compare: BackgroundTasks vs Celery conceptually
- Deliverable: Background job endpoint that "runs a long task" and stores status
- Resource: https://fastapi.tiangolo.com/tutorial/background-tasks/

- [ ] **Day 4 — WebSockets (Streaming Responses)**
- Deliverable: WebSocket endpoint that streams progress updates
- Resource: https://fastapi.tiangolo.com/advanced/websockets/

- [ ] **Day 5 — Testing APIs**
- Deliverable: 6–10 integration tests with `pytest` + `httpx`
- Resource: https://fastapi.tiangolo.com/tutorial/testing/

- [ ] **Day 6 — Project: Task Queue API**
- Build: FastAPI + Postgres + Redis queue (simple)
- Deliverable: README + architecture diagram

- [ ] **Day 7 — Go: Goroutines + Concurrency**
- Study: Goroutines, channels, WaitGroups
- Deliverable: Write a Go program that spins up 100 goroutines and compare mental model to Python asyncio
- Resource: https://tour.golang.org/concurrency/1

---

### WEEK 3: Advanced RAG + Vector Engineering

- [ ] **Day 1 — Embedding Model Selection**
- Deliverable: Compare 2 embedding models on 20 queries
- Resource: https://huggingface.co/blog/getting-started-with-embeddings

- [ ] **Day 2 — Hybrid Search (BM25 + Vectors)**
- Deliverable: Implement a hybrid retrieval function
- Resource: https://www.pinecone.io/learn/hybrid-search/

- [ ] **Day 3 — Reranking with Cross-Encoders**
- Deliverable: Rerank top-20 results and report improvement
- Resource: https://txt.cohere.com/rerank/

- [ ] **Day 4 — GraphRAG (Concept + Mini Demo)**
- Deliverable: Small Neo4j graph + retrieval experiment
- Resource: https://neo4j.com/blog/genai/advanced-rag-techniques/

- [ ] **Day 5 — Evaluation**
- Deliverable: Run RAGAS or Phoenix on a small test set
- Resource: https://docs.ragas.io/en/stable/

- [ ] **Day 6 — Project: Legal Document Search (Hybrid Retrieval)**
- Deliverable: Query UI (simple) + citations

- [ ] **Day 7 — Go: Error Handling + Interfaces**
- Study: `if err != nil` pattern, Go interfaces, why interfaces enable "swappable" AI tools
- Deliverable: Build a simple file reader in Go with proper error handling
- Resource: https://go.dev/doc/effective_go#errors

---

### WEEK 4: Agentic AI + Tool Use

- [ ] **Day 1 — LangGraph Basics**
- Deliverable: A simple state machine agent
- Resource: https://langchain-ai.github.io/langgraph/

- [ ] **Day 2 — Self-Correction Loop**
- Deliverable: Agent that critiques and retries once
- Resource: https://blog.langchain.dev/self-reflection-rag/

- [ ] **Day 3 — Tool Calling**
- Deliverable: Agent calls 1–2 local Python tools (calculator, web fetch mock)
- Resource: https://platform.openai.com/docs/guides/function-calling

- [ ] **Day 4 — Multi-Agent Patterns**
- Deliverable: Short notes comparing "crew" vs "graph" orchestration
- Resource: https://www.crewai.com/

- [ ] **Day 5 — MCP (Concept + Setup)**
- Deliverable: Write setup steps + what problem MCP solves
- Resource: https://www.anthropic.com/mcp

- [ ] **Day 6 — Project: AI Travel Agent (Simulated Bookings)**
- Deliverable: Multi-step itinerary generator + tool calls

- [ ] **Day 7 — Go: HTTP + JSON**
- Study: Go's `net/http`, encoding/decoding JSON with `encoding/json`
- Deliverable: Write a Go HTTP server that accepts a JSON request and returns a JSON response
- Resource: https://gobyexample.com/http-servers

---

## PHASE 2: Go Deep Dive + Databases + Search (Weeks 5–8)

---

### WEEK 5: System Design for AI + Go Solidification

- [ ] **Day 1 — Latency and Throughput Basics (P50 vs P95 vs P99)**
- Study: What percentile latency means, why it matters for AI APIs

- [ ] **Day 2 — Cost Controls (Token Budgets, Caching, Batching)**
- Study: How to keep AI API costs from spiralling

- [ ] **Day 3 — Rate Limits + Backpressure**
- Study: How to build a "shield" that protects your AI backend
- Go: Implement a simple rate limiter in Go
- Resource: https://github.com/uber-go/ratelimit

- [ ] **Day 4 — Storage Choices (Postgres vs Redis vs Vector DB)**
- Study: When to use which, tradeoffs for AI workloads

- [ ] **Day 5 — Observability (Logs, Traces, Metrics)**
- Study: What good monitoring of an AI system looks like
- Resource: https://langfuse.com/

- [ ] **Day 6 — Design Exercise: "10k requests/sec AI Endpoint"**
- Deliverable: Architecture diagram + written explanation of your design decisions

- [ ] **Day 7 — Review + Write**
- Deliverable: One-page system design write-up
- Go: Read through Go's standard library `sync` package — Mutex, RWMutex, Once

---

### WEEK 6: NoSQL + Go Data Layer

- [ ] **Day 1 — Go Interfaces + Generics**
- Study: Why interfaces are the secret to "swappable" AI tools, Go generics basics
- Deliverable: Write one generic function that works across multiple types
- Resource: https://go.dev/doc/tutorial/generics

- [ ] **Day 2 — MongoDB Basics**
- Study: Why NoSQL for "Agent Thought Logs", basic CRUD
- Deliverable: Store and query agent logs in MongoDB
- Resource: https://university.mongodb.com/

- [ ] **Day 3 — Redis for Caching**
- Study: Session data, semantic caching, why Redis is fast
- Deliverable: Cache AI responses in Redis — if same query, skip the LLM call
- Resource: https://university.redis.com/

- [ ] **Day 4 — Go + Redis**
- Deliverable: Build a high-speed cache layer in Go using go-redis
- Resource: https://github.com/redis/go-redis

- [ ] **Day 5 — Distributed Locking + Logging Architectures**
- Study: Redlock algorithm, ELK Stack / Loki for watching agent behavior
- Resource: https://redis.io/docs/latest/develop/use/patterns/distributed-locks/

- [ ] **Day 6 — Project: Agent Activity Feed**
- Build: Real-time feed showing what your agent is "thinking" using Redis Pub/Sub
- Resource: https://fastapi.tiangolo.com/advanced/websockets/

- [ ] **Day 7 — Review**
- Deliverable: Written notes — "When to use SQL vs NoSQL for AI systems"

---

### WEEK 7: Vector Databases (RAG Foundation)

- [ ] **Day 1 — Vector Theory**
- Study: What is a vector, cosine similarity, why meaning becomes geometry
- Resource: https://www.pinecone.io/learn/vector-database/

- [ ] **Day 2 — Embeddings 101**
- Study: How sentences become lists of numbers
- Deliverable: Use sentence-transformers to embed 20 sentences, print the similarity scores
- Resource: https://huggingface.co/sentence-transformers

- [ ] **Day 3 — ChromaDB / Qdrant (Local)**
- Deliverable: Install a local vector DB, store 100 sentences, search for most similar
- Resource: https://docs.trychroma.com/

- [ ] **Day 4 — Pinecone (Cloud)**
- Deliverable: Set up a free Pinecone account, run a scale test
- Resource: https://docs.pinecone.io/guides/getting-started/quickstart

- [ ] **Day 5 — Go + Vector DB Client**
- Deliverable: Write a Go client to query Qdrant
- Resource: https://github.com/qdrant/go-client

- [ ] **Day 6 — Project: The Memory Bank**
- Build: Upload a 50-page PDF, chunk it, embed it, and search it with a query interface
- Resource: https://python.langchain.com/docs/modules/data_connection/vectorstores/

- [ ] **Day 7 — Review**
- Test different chunk sizes (500 chars vs 1000 chars) and document which gives better retrieval

---

### WEEK 8: Semantic Search + Context Injection

- [ ] **Day 1 — Semantic Search**
- Study: How meaning-based search differs from keyword search
- Deliverable: Build a search engine where "fruit" finds "apple"
- Resource: https://www.deeplearning.ai/short-courses/vector-databases-embeddings-applications/

- [ ] **Day 2 — Reranking (Cross-Encoders)**
- Deliverable: Take top-20 results, rerank with a cross-encoder, compare before/after quality
- Resource: https://www.mixedbread.ai/blog/reranking

- [ ] **Day 3 — Metadata Filtering**
- Deliverable: Filter vector search results by date range or author tag
- Resource: https://docs.trychroma.com/guides#filtering-by-metadata

- [ ] **Day 4 — Hybrid Search Advanced**
- Study: Reciprocal Rank Fusion (RRF) combining BM25 + vectors
- Resource: https://weaviate.io/blog/hybrid-search-explained

- [ ] **Day 5 — Go-Based Ingestion Pipeline**
- Deliverable: Go script that watches a folder and auto-uploads new files to your vector DB
- Resource: https://github.com/fsnotify/fsnotify

- [ ] **Day 6 — Project: Technical Documentation Assistant**
- Build: Index FastAPI docs, ask natural language questions, get cited answers

- [ ] **Day 7 — Phase 2 Review**
- Ensure your vector store, Redis cache, and Postgres are all connected and working together

---

## PHASE 3: LLM Intelligence Layer (Weeks 9–12)

---

### WEEK 9: Prompt Engineering + Local Inference

- [ ] **Day 1 — Advanced Prompting Techniques**
- Study: Chain-of-Thought (CoT), Few-Shot, ReAct prompting
- Deliverable: Build a "reasoning" script that solves logic puzzles step by step
- Resource: https://www.promptingguide.ai/

- [ ] **Day 2 — Local LLM Setup (Ollama)**
- Deliverable: Install Ollama, run Llama 3 or Mistral locally, measure tokens/sec
- Resource: https://ollama.com/

- [ ] **Day 3 — Python + Go LLM Clients**
- Deliverable: Write both a Python script and a Go script that call your local Ollama API to summarize a text file
- Resource: https://github.com/ollama/ollama/blob/main/docs/api.md

- [ ] **Day 4 — Structured Outputs (JSON Mode)**
- Study: How to force LLM output into a schema your Go backend can parse safely
- Deliverable: Get your local model to always return valid JSON matching a Pydantic schema
- Resource: https://platform.openai.com/docs/guides/structured-outputs

- [ ] **Day 5 — Understanding Transformers**
- Study: Attention mechanism, context windows, why token limits exist
- Resource: https://www.youtube.com/watch?v=wjZofJX0v4M (3Blue1Brown)

- [ ] **Day 6 — Project: Local AI Summarizer**
- Build: CLI tool in Go that takes a long document, sends to local Python LLM service, returns a bulleted summary

- [ ] **Day 7 — Review**
- Compare cost and latency: GPT-4o (cloud) vs Llama 3 (local) — document your findings

---

### WEEK 10: The Full RAG Pipeline

- [ ] **Day 1 — RAG Architecture**
- Study: The full flow — User Query → Embedding → Vector Search → Context Injection → LLM Answer
- Resource: https://www.pinecone.io/learn/retrieval-augmented-generation/

- [ ] **Day 2 — Document Chunking Strategies**
- Study: Recursive character splitting vs semantic chunking
- Deliverable: Test both on the same document and compare retrieval quality
- Resource: https://python.langchain.com/docs/modules/data_connection/document_transformers/

- [ ] **Day 3 — Building a Simple RAG in Python**
- Deliverable: "Chat with your TXT files" using FAISS + sentence-transformers
- Resource: https://faiss.ai/

- [ ] **Day 4 — Advanced Retrieval (Query Expansion)**
- Deliverable: Use an LLM to rewrite one user question into 3 better questions, then search with all 3
- Resource: https://docs.llamaindex.ai/en/stable/examples/query_transformations/

- [ ] **Day 5 — Go-Based RAG Ingestion**
- Deliverable: Go service that detects new files and auto-generates embeddings
- Resource: https://github.com/sashabaranov/go-openai

- [ ] **Day 6 — Project: The Codebase Expert**
- Build: Index your own GitHub projects, ask natural language questions about your own code

- [ ] **Day 7 — Optimization Review**
- Try different Top-K values (3 chunks vs 10) and document how it affects accuracy and cost

---

### WEEK 11: Advanced RAG Techniques

- [ ] **Day 1 — Hybrid Search (Lexical + Semantic + RRF)**
- Study: Why pure vector search misses exact terms like model names or version numbers
- Deliverable: Implement Reciprocal Rank Fusion combining BM25 + vectors
- Resource: https://www.pinecone.io/learn/hybrid-search/

- [ ] **Day 2 — Reranking with Cross-Encoders**
- Deliverable: Rerank top-10 results using a local BGE model or Cohere, measure improvement
- Resource: https://www.mixedbread.ai/blog/reranking

- [ ] **Day 3 — Context Compression + Filtering**
- Study: How to send only the relevant sentences to the LLM instead of entire chunks
- Resource: https://python.langchain.com/docs/modules/data_connection/retrievers/contextual_compression/

- [ ] **Day 4 — Query Expansion (Multi-Query)**
- Deliverable: Generate 3 query variants using your local Llama, search with all, merge results
- Resource: https://docs.llamaindex.ai/en/stable/examples/query_transformations/

- [ ] **Day 5 — GraphRAG Basics**
- Study: Difference between Vector RAG and Graph RAG (relationship-aware retrieval)
- Resource: https://microsoft.github.io/graphrag/

- [ ] **Day 6 — Project: The "Super-Searcher"**
- Build: RAG system using both hybrid search and reranking on a complex technical manual

- [ ] **Day 7 — Edge Case Testing**
- Test your system with very broad and very specific questions — document where it fails

---

### WEEK 12: Evaluation + Guardrails

- [ ] **Day 1 — RAGAS Framework**
- Study: Faithfulness (did the AI lie?) and Answer Relevancy (did it answer the question?)
- Deliverable: Run RAGAS on your Super-Searcher project
- Resource: https://docs.ragas.io/en/stable/

- [ ] **Day 2 — LLM-as-a-Judge (G-Eval)**
- Deliverable: Use a smarter model to grade the answers of your faster model
- Resource: https://www.confident-ai.com/blog/llm-evaluation-metrics-everything-you-need-for-llm-evaluation

- [ ] **Day 3 — Guardrails**
- Study: Jailbreak checks, topic restrictions, safety layers
- Deliverable: Implement a check that refuses off-topic or harmful requests
- Resource: https://github.com/guardrails-ai/guardrails

- [ ] **Day 4 — Creating a Golden Dataset**
- Deliverable: Curate 20 perfect Question-Answer pairs from your data as a permanent benchmark

- [ ] **Day 5 — Latency Monitoring**
- Deliverable: Track how long each step takes: retrieval, LLM call, formatting
- Resource: https://langfuse.com/

- [ ] **Day 6 — Project: The Safe Agent**
- Build: Chatbot that refuses certain topics and shows an accuracy score for every answer

- [ ] **Day 7 — Phase 3 Final Review**
- Consolidate all Phase 3 code — you should have a safe, evaluated, and optimized RAG system

---

## PHASE 4: Agentic Frameworks + MCP + MLOps (Weeks 13–16)

---

### WEEK 13: LangGraph + LangChain (State Machines)

- [ ] **Day 1 — Intro to LangGraph**
- Study: Nodes, edges, state — why a graph is better than a linear chain for agents
- Resource: https://langchain-ai.github.io/langgraph/

- [ ] **Day 2 — Function Calling (Tool Use)**
- Deliverable: Teach an LLM to call a Python function you wrote (e.g., get_weather or get_stock_price)
- Resource: https://platform.openai.com/docs/guides/function-calling

- [ ] **Day 3 — Building a Reflection Agent**
- Deliverable: Agent A writes code, Agent B critiques it, loop until it passes
- Resource: https://blog.langchain.dev/self-reflection-rag/

- [ ] **Day 4 — Checkpoints + Persistence**
- Study: How to save agent state to Postgres so it can resume after a crash
- Resource: https://langchain-ai.github.io/langgraph/concepts/persistence/

- [ ] **Day 5 — Go Tools for Python Agents**
- Deliverable: Go microservice that provides tools (calculator, DB lookup) that your LangGraph agent can call over HTTP

- [ ] **Day 6 — Project: The Research Agent**
- Build: Agent that searches Wikipedia, summarizes findings, and asks for next steps when info is missing
- Resource: https://tavily.com/

- [ ] **Day 7 — Tracing Review**
- Trace your agent's decision-making using LangSmith or Langfuse — understand where it goes wrong

---

### WEEK 14: Multi-Agent Systems (CrewAI)

- [ ] **Day 1 — Introduction to CrewAI**
- Study: Roles, goals, backstories — how to design agents that behave like specialists
- Resource: https://docs.crewai.com/

- [ ] **Day 2 — Sequential vs Hierarchical Processes**
- Study: "Relay Race" (Sequential) vs "Manager-Employee" (Hierarchical) workflows
- Resource: https://docs.crewai.com/concepts/processes

- [ ] **Day 3 — Custom Tools for CrewAI**
- Deliverable: Custom tool that lets a CrewAI agent read data from your Postgres database
- Resource: https://docs.crewai.com/concepts/tools

- [ ] **Day 4 — Agent Collaboration**
- Deliverable: Set up a "Content Crew" — Researcher, Writer, Fact-Checker passing data to each other

- [ ] **Day 5 — Error Handling in Crews**
- Study: What happens when an agent fails, Max Iterations to prevent infinite loops
- Deliverable: Add failure handling and iteration limits to your crew

- [ ] **Day 6 — Project: Automated Job Hunter**
- Build: One agent finds job listings, one reads your resume, one writes a tailored cover letter

- [ ] **Day 7 — Review**
- Analyze token cost of multi-agent run vs single-agent run — document the tradeoffs

---

### WEEK 15: Model Context Protocol (MCP)

- [ ] **Day 1 — What is MCP?**
- Study: Why MCP is becoming the "USB-C for AI" — standardizing how agents talk to external services
- Resource: https://modelcontextprotocol.io/introduction

- [ ] **Day 2 — Building an MCP Server in Python**
- Deliverable: Server that exposes a resource (your local technical notes) to an AI client
- Resource: https://modelcontextprotocol.io/tutorials/building-mcp-with-llms

- [ ] **Day 3 — Connecting Go to MCP**
- Deliverable: Small Go service that acts as a "Tool" for an MCP-enabled agent
- Resource: https://github.com/mark3labs/mcp-go

- [ ] **Day 4 — Creating Prompts as Resources**
- Study: How to serve standardized prompts via MCP so all agents use the same instruction set
- Resource: https://modelcontextprotocol.io/docs/concepts/prompts

- [ ] **Day 5 — Security + Permissions**
- Study: Read-only vs Read-write permissions, protecting sensitive data in MCP servers
- Resource: https://modelcontextprotocol.io/docs/concepts/architecture

- [ ] **Day 6 — Project: The Desktop Oracle**
- Build: MCP server that lets an AI agent search your local PDF notes and Go code simultaneously
- Resource: https://modelcontextprotocol.io/tutorials/building-a-client

- [ ] **Day 7 — Review**
- Test your MCP server using the MCP Inspector tool

---

### WEEK 16: MLOps + Agent Observability

- [ ] **Day 1 — Tracing with Langfuse**
- Deliverable: Integrate tracing into your agents — see exactly which tool failed and why a response was slow
- Resource: https://langfuse.com/docs

- [ ] **Day 2 — Dockerizing AI Services**
- Deliverable: Write a Dockerfile for your Python agent and Go backend, make them communicate on a Docker network
- Resource: https://docs.docker.com/get-started/

- [ ] **Day 3 — Prompt Versioning**
- Study: How to track prompt changes so you never lose a good prompt
- Deliverable: Set up a simple prompt versioning system using Git tags or W&B
- Resource: https://wandb.ai/site/

- [ ] **Day 4 — Cost + Token Monitoring**
- Deliverable: Build a simple dashboard tracking how many tokens your agents are spending per run
- Resource: https://github.com/BerriAI/litellm

- [ ] **Day 5 — CI/CD for ML**
- Study: How to set up GitHub Actions so every push auto-tests and builds your Docker images
- Resource: https://cml.dev/

- [ ] **Day 6 — Project: The Production Dashboard**
- Build: Deploy your agent + backend with docker-compose, view live traces in Langfuse

- [ ] **Day 7 — Review**
- Verify your "self-healing" logic — if a container crashes, does it restart automatically?

---

## PHASE 5: Math + Fine-Tuning + Scale (Weeks 17–20)

---

### WEEK 17: Linear Algebra + Calculus for ML

- [ ] **Day 1 — Vectors, Matrices, Dot Products**
- Study: Why matrix multiplication is at the heart of every neural network
- Deliverable: 20 practice problems
- Resource: https://www.3blue1brown.com/topics/linear-algebra

- [ ] **Day 2 — Matrix Operations in NumPy**
- Deliverable: Implement common ML math operations from scratch using NumPy (no PyTorch yet)

- [ ] **Day 3 — Gradients + Partial Derivatives**
- Study: What a gradient actually is, why we follow it downhill
- Deliverable: 20 calculus practice problems
- Resource: https://www.khanacademy.org/math/multivariable-calculus

- [ ] **Day 4 — The Chain Rule (Why Backprop Works)**
- Study: How error flows backwards through a network
- Deliverable: Write out the chain rule by hand for a 3-layer network

- [ ] **Day 5 — Probability + Statistics for ML**
- Study: Distributions, Bayes' theorem, softmax intuition

- [ ] **Day 6 — Math Applied: Implement Dot-Product Attention**
- Build: Implement a simple attention mechanism from scratch using only NumPy

- [ ] **Day 7 — Notes + Review**
- Deliverable: Your own written summary: "The math behind transformers in plain English"

---

### WEEK 18: PyTorch Mastery

- [ ] **Day 1 — PyTorch Tensors + Autograd**
- Study: How tensors differ from NumPy arrays, what autograd does automatically
- Resource: https://pytorch.org/tutorials/beginner/basics/intro.html

- [ ] **Day 2 — Building a Neural Network with nn.Module**
- Deliverable: Build and train a simple classifier on a toy dataset

- [ ] **Day 3 — Custom Training Loop**
- Deliverable: Write a full training loop from scratch — forward pass, loss, backward, optimizer step

- [ ] **Day 4 — Debugging PyTorch**
- Study: Common shape errors, gradient issues, how to debug NaN loss
- Deliverable: Intentionally break your training loop 3 ways and fix each one

- [ ] **Day 5 — GPU Training**
- Deliverable: Move your training loop to GPU, measure speedup
- Resource: https://pytorch.org/docs/stable/cuda.html

- [ ] **Day 6 — Mini Project: Train a Small Model End-to-End**
- Build: Train a text classifier on a real dataset, report accuracy + training time

- [ ] **Day 7 — Review**
- Write a debugging checklist for PyTorch training — you'll use this forever

---

### WEEK 19: LLM Fine-Tuning (LoRA + QLoRA)

- [ ] **Day 1 — PEFT Concepts**
- Study: Why fine-tune vs prompt, what parameter-efficient means
- Resource: https://huggingface.co/docs/peft/index

- [ ] **Day 2 — LoRA Training Run**
- Deliverable: Run a LoRA fine-tune on a small model using HuggingFace
- Resource: https://huggingface.co/docs/peft/conceptual_guides/lora

- [ ] **Day 3 — Dataset Preparation**
- Deliverable: Prepare a clean instruction dataset using HuggingFace `datasets`
- Resource: https://huggingface.co/docs/datasets/index

- [ ] **Day 4 — Quantization Basics (QLoRA)**
- Study: How quantization shrinks a model without destroying quality
- Resource: https://huggingface.co/blog/4bit-transformers-bitsandbytes

- [ ] **Day 5 — Unsloth / Axolotl Acceleration**
- Deliverable: Run your fine-tune 2x faster using Unsloth
- Resource: https://unsloth.ai/

- [ ] **Day 6 — Project: Fine-Tune a Small Model**
- Build: Fine-tune a model on a domain-specific tiny dataset (e.g., your own notes)

- [ ] **Day 7 — Benchmark**
- Compare your fine-tuned model vs a hosted model on 10 test questions — document honestly

---

### WEEK 20: High-Performance Inference + Kubernetes

- [ ] **Day 1 — Run a vLLM Server**
- Deliverable: Serve your local model through vLLM, measure tokens/sec
- Resource: https://docs.vllm.ai/en/latest/

- [ ] **Day 2 — PagedAttention Concepts**
- Study: Why vLLM is faster than naive inference — how KV cache paging works
- Resource: https://vllm.ai/blog

- [ ] **Day 3 — Kubernetes Basics for Serving**
- Study: Pods, Deployments, Services — why K8s for a fleet of agents
- Resource: https://kubernetes.io/docs/tutorials/

- [ ] **Day 4 — Auto-Scaling LLM Workers**
- Study: Horizontal Pod Autoscaler — if 100 users hit your agent, spin up 5 more containers
- Resource: https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/

- [ ] **Day 5 — Cost Estimation**
- Deliverable: Estimate cost per 1M tokens for your vLLM setup vs OpenAI API

- [ ] **Day 6 — Project: Scalable Chat API + Monitoring**
- Build: vLLM-backed chat API with latency monitoring and auto-restart on failure

- [ ] **Day 7 — Review**
- Write a one-page guide: "How I would serve 10,000 LLM requests per day"

---

## PHASE 6: Capstone + Portfolio + Job Hunt (Weeks 21–24)

---

### WEEK 21: Capstone Project — Build

- [ ] **Day 1 — Identify Your Capstone Problem**
- Research a real-world AI problem worth solving (e.g., document intelligence, agent for a workflow, RAG over a domain)
- Deliverable: Written problem statement + why it matters

- [ ] **Day 2 — System Architecture Design**
- Design the full stack: Go Gateway → Python Agent Logic → Vector DB → Tool Use → Monitoring
- Deliverable: Architecture diagram

- [ ] **Day 3 — Repository Setup**
- Create a professional monorepo: `/backend`, `/agents`, `/frontend`, `/deploy`
- Deliverable: Clean repo with initial README

- [ ] **Day 4 — Core Logic Implementation**
- Code the primary agent loop with proper error handling and logging

- [ ] **Day 5 — Integration**
- Connect your Go API to the Python agent — end-to-end request flow working

- [ ] **Day 6 — Early Testing**
- Feed real data into the system, document every bug you find

- [ ] **Day 7 — README Update**
- Write the "Why" and "How" sections of your README — make it compelling

---

### WEEK 22: Capstone Polish + UI

- [ ] **Day 1–3 — Build a Simple Frontend**
- Use React or a simple HTML/JS dashboard to show the agent's thought process
- Resource: https://sdk.vercel.ai/docs

- [ ] **Day 4 — Performance Optimization**
- Benchmark your system end-to-end, identify and fix the slowest step

- [ ] **Day 5 — Demo Video**
- Record a 2-minute Loom video explaining your project — this is what UK recruiters actually watch

- [ ] **Day 6 — Open Source**
- Write a blog post about your capstone and share it on LinkedIn and Reddit

- [ ] **Day 7 — Final GitHub Commit**
- Clean up your repo, add license, badges, and screenshots

---

### WEEK 23: Portfolio + Interview Prep

- [ ] **Day 1 — GitHub Overhaul**
- Make your top 3 repos look like professional products: licenses, badges, clean code, good READMEs

- [ ] **Day 2 — The AI Resume**
- Use engineer-speak: "Engineered a multi-agent orchestration system using LangGraph + Go, reducing latency by 30%"
- Deliverable: Updated CV reviewed by a peer

- [ ] **Day 3 — System Design Interview Practice**
- Practice: "How would you design a system that handles 1M agent tasks per day?"
- Resource: https://github.com/donnemartin/system-design-primer

- [ ] **Day 4 — Mock Interviews**
- Do 2 mock technical interviews — coding + system design
- Resource: https://interviewing.io/

- [ ] **Day 5 — AI Ethics + Safety Questions**
- Prepare for: "How do you handle hallucinations in a financial context?" or "How do you prevent bias in your agents?"

- [ ] **Day 6 — Coding Interview Practice**
- Practice a rate limiter in Go and a reranker in Python on paper — no IDE
- Focus: async patterns, agent patterns, vector search

- [ ] **Day 7 — Refine Your Story**
- Be ready to talk about your 24-week journey clearly and confidently

---

### WEEK 24: The Final Push

- [ ] **Day 1–3 — Aggressive Applications**
- Apply to 10 target roles and 20 backup roles
- Tailor each cover letter using your own AI agent

- [ ] **Day 4 — LinkedIn Optimization**
- Headline: "Backend & AI Engineer | AI Agents (Go/Python) | Available [Month] 2026"
- Message 5 engineers in your target companies — ask about their AI challenges, not for a job

- [ ] **Day 5 — Personal Website**
- One clean page: who you are, your projects, your contact
- Keep it simple — it just needs to exist and load fast

- [ ] **Day 6 — Final Review**
- Everything public, everything polished, everything linked from your CV

- [ ] **Day 7 — Done.**
- You are now a Backend & AI Engineer.
- Rest. Then start applying hard.

---

## Quick Reference

| Phase | Weeks | Focus |
|---|---|---|
| Phase 1 | 1–4 | Python mastery + async + FastAPI + RAG + Agents + Go intro |
| Phase 2 | 5–8 | System design + Go data layer + Vector DBs + Semantic search |
| Phase 3 | 9–12 | LLM prompting + Full RAG pipeline + Evaluation + Guardrails |
| Phase 4 | 13–16 | LangGraph + CrewAI + MCP + MLOps + Docker |
| Phase 5 | 17–20 | Math + PyTorch + Fine-tuning + vLLM + Kubernetes |
| Phase 6 | 21–24 | Capstone project + Portfolio + Job hunt |

**Daily rhythm:** Study → Build → Document. Never skip the deliverable.
**Go cadence:** 1–2 days per week woven in throughout Phases 1–4, then used naturally in Phase 5–6 projects.
