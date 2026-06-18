# AI & Backend Engineer — Roadmap Overview
**Target: Job-ready by December 2026**
**Stack: Python + Go | 4–6 hours/day**
**Roles: AI/ML Engineering · AI Agents · Backend Engineering**

---

## The Goal

To get hired as a Backend/AI Engineer you need to show two things: you can build the **pipes** (Backend) and the **brain** (AI). This roadmap builds both simultaneously — Python owns the AI/ML layer, Go handles the high-throughput infrastructure layer. They work together, not against each other.

---

## Phase Overview

### Phase 1: Python Mastery + Go Foundations (Weeks 1–4)
**Goal:** Move from writing scripts to building systems.

- **Python:** Async programming with `asyncio`, Pydantic v2 for data validation, FastAPI for APIs, PostgreSQL and Redis for persistence
- **AI intro:** Vector databases (Qdrant/Pinecone), embeddings, hybrid RAG, LangGraph agents, tool calling, MCP basics
- **Go intro:** Syntax, structs, goroutines, HTTP servers — introduced gradually on Day 7s so it doesn't disrupt Python momentum
- **Key deliverables:** Async News Aggregator, Task Queue API, Legal Document Search, AI Travel Agent

---

### Phase 2: Go Deep Dive + Databases + Search (Weeks 5–8)
**Goal:** Build the infrastructure layer that makes AI systems production-worthy.

- **System design:** Latency (P50/P95/P99), cost controls, rate limiting, backpressure, storage tradeoffs
- **Go:** Interfaces, generics, Redis client, ingestion pipelines, file watchers
- **Databases:** MongoDB for agent logs, Redis for semantic caching, distributed locking
- **Vector search:** ChromaDB/Qdrant locally, Pinecone at scale, metadata filtering, hybrid search with RRF
- **Key deliverables:** Agent Activity Feed, The Memory Bank (50-page PDF search), Technical Documentation Assistant

---

### Phase 3: LLM Intelligence Layer (Weeks 9–12)
**Goal:** Understand how the brain works and make it reliable.

- **Local inference:** Ollama, Llama 3/Mistral running locally, structured JSON outputs, transformer fundamentals
- **Full RAG pipeline:** Chunking strategies, FAISS, query expansion, Go-based ingestion, codebase Q&A
- **Advanced RAG:** Hybrid search + RRF, cross-encoder reranking, context compression, GraphRAG concepts
- **Evaluation (the "senior" skill):** RAGAS for faithfulness and relevancy, LLM-as-a-Judge (G-Eval), golden datasets, guardrails against jailbreaks
- **Key deliverables:** Local AI Summarizer, The Codebase Expert, The Super-Searcher, The Safe Agent

---

### Phase 4: Agentic Frameworks + MCP + MLOps (Weeks 13–16)
**Goal:** Build autonomous systems that can use tools, collaborate, and run in production.

- **Agents:** LangGraph state machines, reflection agents, tool calling, Postgres-backed checkpointing
- **Multi-agent:** CrewAI roles and goals, sequential vs hierarchical processes, custom tools, error handling
- **MCP:** Why it exists, building Python MCP servers, connecting Go services as MCP tools, permissions
- **MLOps:** Langfuse tracing, Docker, prompt versioning, token cost monitoring, CI/CD with GitHub Actions
- **Key deliverables:** Research Agent, Automated Job Hunter, Desktop Oracle, Production Dashboard

---

### Phase 5: Math + Fine-Tuning + Scale (Weeks 17–20)
**Goal:** Understand how the models actually work and how to deploy them at scale.

- **Math:** Linear algebra, calculus (chain rule, gradients), probability — applied directly to ML concepts
- **PyTorch:** Tensors, autograd, custom training loops, GPU training, debugging NaN loss
- **Fine-tuning:** LoRA and QLoRA with HuggingFace PEFT, dataset preparation, quantization, Unsloth acceleration
- **Inference at scale:** vLLM, PagedAttention, Kubernetes basics, Horizontal Pod Autoscaler, cost estimation
- **Key deliverables:** Train a small model end-to-end, LoRA fine-tune on domain data, Scalable Chat API

---

### Phase 6: Capstone + Portfolio + Job Hunt (Weeks 21–24)
**Goal:** Turn everything into a portfolio that gets you hired.

- **Capstone project:** A real-world AI system — full stack: Go gateway → Python agent → vector DB → tool use → monitoring
- **Portfolio:** GitHub overhaul, demo video, personal website, engineer-speak resume
- **Job hunt:** Target applications, LinkedIn optimization, mock interviews (system design + coding), networking with London engineers

---

## Capstone Project Ideas

### Project 1: The "Regulatory Analyst" (RAG + Fine-Tuning)
The UK has strict financial laws. Build an AI that helps teams stay compliant.
- **Data:** UK Financial Conduct Authority (FCA) handbook
- **AI:** RAG with hybrid search + reranking so users can ask natural language questions about the law
- **Custom part:** Fine-tune a small model (Llama-3-8B via LoRA) on formal legal English so it answers in the correct professional tone
- **Stack:** FastAPI + Qdrant + LangGraph + Go ingestion pipeline + Langfuse monitoring

### Project 2: The "Fintech Guard" (Backend + Agents)
Since London Fintech (Monzo/Revolut) is a target, build a system that detects fraudulent patterns in transaction logs.
- **Backend:** FastAPI + PostgreSQL + Go API gateway
- **AI:** Anomaly detection model (PyTorch) + LangGraph agent that explains *why* a transaction was flagged
- **The twist:** Explainable AI dashboard — "Flagged because travel distance > 500km in 2 hours"
- **Stack:** FastAPI + Postgres + Redis + PyTorch + React dashboard

---

## Target Companies + Realistic Assessment

**AI Startups (Wayve, Stability AI, smaller AI firms)**
They care more about your GitHub than your degree. Fine-tuning models, deploying agents, and showing working systems is what gets you in. Chances: high.

**London Fintech (Monzo, Starling, Revolut)**
Competitive but achievable. They will grill you on system design — "How do you handle 10,000 AI requests per second without crashing?" Your Go knowledge is a genuine differentiator here. Chances: high with strong portfolio.

**Big Tech (Google/Meta London)**
AI Engineering (product side) is more accessible than AI Research. Your portfolio is your ticket in at the junior level — a Master's is expected for research roles, not engineering. Chances: medium, worth applying.

---

## Go + Python — Why the Combination Works

Python owns the AI/ML ecosystem — every major library (PyTorch, LangChain, HuggingFace, FAISS) is Python-first. You're not choosing Python for AI, the ecosystem is choosing it for you.

Go is exceptional at handling large numbers of concurrent requests cheaply — API gateways, ingestion pipelines, tooling layers where you need raw throughput without Python's GIL limitations.

In production AI systems this split is common architecture: Go handles the high-traffic outer layer, Python handles the intelligence inner layer. They communicate over HTTP. That's not a compromise — that's good engineering.

**Rule:** If Go ever starts slowing down your Python or AI learning, pause it and return later. Python fluency matters more than Go at the junior level. Go is your differentiator, not your baseline.

---

## The Daily Rhythm

**Study → Build → Document. Never skip the deliverable.**

Understanding a concept without building something from it is not learning — it's reading. The deliverables are non-negotiable.

| Phase | Weeks | Primary Focus |
|---|---|---|
| 1 | 1–4 | Python async + FastAPI + RAG + Agents + Go intro |
| 2 | 5–8 | System design + Go data layer + Vector DBs + Semantic search |
| 3 | 9–12 | Local LLMs + Full RAG pipeline + Evaluation + Guardrails |
| 4 | 13–16 | LangGraph + CrewAI + MCP + Docker + CI/CD |
| 5 | 17–20 | Math + PyTorch + Fine-tuning + vLLM + Kubernetes |
| 6 | 21–24 | Capstone + Portfolio + Job hunt |
