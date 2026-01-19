# TODO.md

## AGI-Inspired Cross-Specialty Reasoning System for Rare Disease Diagnosis

This document provides a complete step-by-step task list for implementing the project locally, aligned with the system architecture, models, tools, and libraries.

---

## PHASE 0: Project Setup and Environment

### Repository and Environment Setup

* Create a GitHub repository
* Initialize Python virtual environment
* Create the following folder structure:

```
src/
  ingestion/
  timeline/
  rag/
  agents/
  orchestrator/
  react_loop/
  synthesis/
  output/
data/
  raw/
  processed/
  vectorstore/
docs/
TODO.md
```

### Dependency Installation

* Install Python 3.10 or higher
* Install Ollama locally
* Pull a local LLM model:

  * llama3:8b or mistral:7b
* Install required Python libraries:

  * langgraph
  * langchain
  * chromadb
  * sentence-transformers
  * spacy
  * pdfplumber or PyPDF2
  * networkx
  * numpy
  * pandas

---

## PHASE 1: Data Ingestion Layer (Clinical Intake)

### Unstructured Data Collection

* Add sample unstructured medical notes (text files)
* Add sample PDF discharge summaries
* Generate synthetic patient data using Synthea (JSON format)

### Clinical Data Parsing

* Implement LLM-based parsing of medical text
* Extract the following information:

  * Symptoms
  * Age or time references
  * Clinical entities
* Normalize symptom terminology

Tools and Libraries:

* Local LLM (Llama-3 or Mistral via Ollama)
* spaCy
* pdfplumber or PyPDF2
* Python preprocessing scripts

---

## PHASE 2: Timeline Generator (Temporal Memory Construction)

### Chronological Health Graph

* Convert extracted data into a structured timeline
* Tag each symptom with:

  * Age or year
  * Associated medical specialty
* Store timeline as structured JSON

### Optional Graph Representation

* Model symptom relationships using networkx
* Connect symptoms across different years

Tools and Libraries:

* Python data structures
* networkx
* Local LLM with timeline extraction prompt

---

## PHASE 3: Knowledge Layer (RAG Architecture)

### Knowledge Source Preparation

* Collect OMIM disease summaries
* Collect PubMed and NCBI abstracts
* Curate rare disease clinical guidelines

### Vector Store Creation

* Generate embeddings using:

  * sentence-transformers/all-MiniLM-L6-v2
* Store embeddings in ChromaDB

### Semantic Retrieval

* Implement symptom-based semantic search
* Validate relevance of retrieved documents

Tools and Libraries:

* ChromaDB
* SentenceTransformers
* LangChain retriever

---

## PHASE 4: Multi-Agent System (Medical Board)

### Base Agent Setup

* Define a shared LLM interface
* Implement a base agent class

### Specialist Agent Implementation

* Neurology Agent
* Cardiology Agent
* Genetics Agent
* Pediatrics Agent
* Skeptic (Red-Team) Agent

Agent Rules:

* Each agent must use a strict domain-specific prompt
* Agents cannot produce final diagnoses
* Agents may query the RAG system when required

Tools and Libraries:

* LangGraph
* Local LLM
* RAG interface

---

## PHASE 5: Orchestrator Agent (Lead Clinician)

### Orchestration Logic

* Implement global state memory including:

  * Active hypotheses
  * Open diagnostic questions
  * Confidence scores
* Route tasks to appropriate specialist agents
* Decide when to invoke RAG queries
* Determine reasoning termination conditions

Tools and Libraries:

* LangGraph state machine
* Python decision logic

---

## PHASE 6: ReAct Reasoning Loop (Core AGI Engine)

### ReAct Loop Implementation

* Implement THINK step for hypothesis generation
* Implement ACT step:

  * Call specialist agents
  * Query RAG system
* Implement OBSERVE step to collect evidence
* Implement REFLECT step:

  * Revise hypotheses
  * Invoke Skeptic Agent for critique

### Loop Control

* Add stopping criteria:

  * Confidence threshold
  * Maximum number of iterations

Tools and Libraries:

* LangGraph loops
* LLM reasoning prompts

---

## PHASE 7: Diagnosis Synthesizer (Abstraction Layer)

### Hypothesis Integration

* Aggregate outputs from all agents
* Rank possible diagnoses
* Assign confidence scores

Tools and Libraries:

* Local LLM with summarization and ranking prompt
* Python ranking logic

---

## PHASE 8: Explainable Output Layer

### Diagnostic Report Generation

* Generate structured outputs including:

  * Ranked diagnoses
  * Reasoning trace
  * Evidence mapping
  * Citations (OMIM and PubMed)
* Export reports as:

  * Markdown
  * JSON

Tools and Libraries:

* Python reporting utilities
* Markdown and JSON serialization

---

## PHASE 9: Human-in-the-Loop (Safety Layer)

### Manual Review

* Review diagnostic outputs
* Validate reasoning traces
* Record evaluation notes

### Ethical Safeguards

* Ensure system operates strictly as decision support
* Prevent autonomous diagnosis without human review

---

## PHASE 10: Evaluation and Experiments

### Experimental Setup

* Compare single LLM vs multi-agent system
* Compare with and without RAG
* Evaluate early symptom input vs full timeline
* Evaluate system with and without Skeptic Agent

### Evaluation Metrics

* Diagnostic accuracy
* Rank of correct diagnosis
* Hallucination rate
* Reasoning trace quality

---

## PHASE 11: Documentation and Research Paper

### Documentation

* System architecture description
* AGI justification
* Ethical considerations

### Research Paper Writing

* Abstract
* Introduction
* Methodology
* Experiments
* Results
* Conclusion

---

## FINAL VERIFICATION

* End-to-end pipeline runs locally
* Multi-agent collaboration demonstrated
* ReAct reasoning loop functional
* Explainability preserved
* AGI motivation clearly defensible

---

End of TODO Document
