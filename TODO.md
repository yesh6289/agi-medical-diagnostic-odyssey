# TODO.md

## AGI-Inspired Cross-Specialty Reasoning System for Rare Disease Diagnosis

This document provides a step-by-step implementation plan for building an
AGI-inspired multi-agent medical reasoning system using cloud-hosted LLMs,
RAG architecture, and collaborative specialist agents.

---

## PHASE 0: Project Setup and Environment

### Repository Setup

- Create GitHub repository
- Add README.md and project description
- Add .gitignore (exclude .env, outputs, virtual env)

### Python Environment

- Create virtual environment
- Install Python 3.10+
- Install dependencies:

  - requests
  - python-dotenv
  - chromadb
  - sentence-transformers
  - spacy
  - pdfplumber / PyPDF2
  - networkx
  - numpy
  - pandas
  - langchain (optional)
  - logging utilities

### Cloud LLM Setup

- Create `.env` file with:

OLLAMA_API_KEY=your_key_here


- Configure Ollama cloud client:

  - host: https://ollama.com
  - Authorization header with API key
  - Use supported cloud models only

Example models:

- mistralai/mistral-7b-instruct
- meta-llama/llama-3-8b-instruct

---

## PHASE 1: Prompt Engineering Framework

### Prompt Objectives

- Clear specialist roles
- No final diagnosis constraint
- Cross-agent communication prompts
- Structured output format
- Concise instructions

---

## PHASE 2: Data Ingestion Layer

### Data Sources

- Synthetic patient data (Synthea)
- Sample clinical notes
- ECG/Echo summaries (mock data)

### Data Processing

- Extract symptoms
- Extract timelines
- Normalize terminology
- Convert to structured JSON

Tools:

- Python preprocessing scripts
- spaCy (optional NER)

---

## PHASE 3: Timeline Construction

### Patient Timeline

- Convert symptoms into chronological health graph
- Tag by specialty:

  - Cardiac
  - Neurological
  - Genetic
  - Pediatric

### Optional Graph Modeling

- Use networkx for symptom relationships
- Track symptom evolution over time

---

## PHASE 4: Knowledge Layer (RAG)

### Knowledge Sources

- OMIM summaries
- PubMed abstracts
- Rare disease clinical references

### Vector Store

- Generate embeddings:

  - sentence-transformers/all-MiniLM-L6-v2

- Store in ChromaDB

### Retrieval Tasks

- Symptom similarity search
- Syndrome correlation support
- Evidence grounding

---

## PHASE 5: Multi-Agent System

### Base Agent Implementation

- Cloud Ollama client wrapper
- Shared prompt template
- Role-specific system prompts

### Specialist Agents

- Neurology Agent
- Cardiology Agent
- Genetics Agent
- Pediatrics Agent
- Skeptic (Red-Team) Agent

Rules:

- No final diagnosis
- Structured reasoning output
- Inter-agent questions allowed

---

## PHASE 6: Orchestrator Agent

### Responsibilities

- Aggregate agent outputs
- Maintain global reasoning state
- Route inter-agent queries
- Trigger RAG retrieval when needed
- Manage reasoning iterations

---

## PHASE 7: ReAct Reasoning Loop

### Implementation

- THINK → Hypothesis generation
- ACT → Call agents / RAG
- OBSERVE → Collect outputs
- REFLECT → Skeptic review

Stopping Criteria:

- Confidence threshold
- Max iteration limit
- Evidence saturation

---

## PHASE 8: Diagnosis Synthesis Layer

### Output Integration

- Combine agent insights
- Rank possible diagnostic hypotheses
- Highlight evidence and uncertainty
- Avoid definitive diagnosis language

Use orchestrator-level LLM reasoning.

---

## PHASE 9: Explainable Output Generation

### Report Components

- Ranked hypotheses
- Reasoning trace
- Evidence citations
- Cross-agent insights

Export formats:

- Markdown report
- JSON structured output

---

## PHASE 10: Human-in-the-Loop Safety

### Validation Steps

- Manual clinician-style review
- Check reasoning consistency
- Flag uncertain outputs

Ensure:

- Decision support only
- No autonomous diagnosis

---

## PHASE 11: Evaluation Strategy

### Experiments

- Single LLM vs multi-agent
- With vs without RAG
- With vs without Skeptic agent
- Early vs full timeline data

### Metrics

- Diagnostic accuracy
- Ranking quality
- Hallucination reduction
- Explainability score

---

## PHASE 12: Documentation & Research Paper

### Documentation

- Architecture explanation
- AGI justification
- Prompt engineering approach
- Ethical considerations

### Research Paper Sections

- Abstract
- Introduction
- Methodology
- Experiments
- Results
- Conclusion

---

## FINAL VERIFICATION CHECKLIST

- Cloud LLM integration working
- Multi-agent communication functional
- RAG retrieval operational
- Explainable output generated
- AGI justification clearly demonstrable

---

End of TODO Document
