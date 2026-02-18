# AGI-Inspired Cross-Specialty Reasoning System for Rare Disease Diagnosis

## Overview

This project implements an AGI-inspired multi-agent medical reasoning system
designed to reduce the "Diagnostic Odyssey" experienced by patients with rare
genetic diseases. The system combines Retrieval-Augmented Generation (RAG),
multi-agent clinical reasoning, synthetic patient datasets, and cloud-hosted
large language models.

It demonstrates cross-specialty reasoning, explainable diagnostic hypothesis
generation, and evidence-grounded clinical analysis. The system is intended
strictly for academic and research purposes.

---

## Key Features

- Multi-agent clinical reasoning (Cardiology, Neurology, Genetics, Pediatrics)
- Skeptic (Red-Team) validation agent
- Retrieval-Augmented Generation using Synthea dataset
- Cloud-based open-source LLM integration via Ollama API
- Explainable diagnostic hypothesis synthesis
- Streamlit UI for user interaction
- Research-focused AGI architecture

---

## System Requirements

### Hardware

- Standard laptop/desktop (tested on Dell Inspiron class machines)
- Minimum 8 GB RAM (16 GB recommended)
- 10+ GB disk space

### Software

- Python 3.10+
- Internet connection (for cloud LLM access)
- Git (recommended)

---

## Project Structure

```
agi-med/
│
├── src/
│ ├── agents/
│ ├── ingestion/
│ ├── timeline/
│ ├── rag/
│ │ ├── build_rag_dataset.py
│ │ └── retrieve_context.py
│ ├── orchestrator/
│ ├── react_loop/
│ ├── synthesis/
│ └── output/
│
├── prompts/
│ ├── cardiology.md
│ ├── neurology.md
│ ├── genetics.md
│ ├── pediatrics.md
│ └── skeptic.md
│
├── data/
│ ├── synthea/
│ │ ├── patients.csv
│ │ ├── conditions.csv
│ │ ├── observations.csv
│ │ └── encounters.csv
│ └── vectorstore/
│
├── app.py
├── run_pipeline.py
├── requirements.txt
├── TODO.md
└── README.md
```


---

## Virtual Environment Setup

### Windows

```
python -m venv agi-med-env
agi-med-env\Scripts\activate
```


### Linux / macOS

```
python3 -m venv agi-med-env
source agi-med-env/bin/activate
```

---

## Install Dependencies

```
pip install --upgrade pip
pip install -r requirements.txt
```

Optional spaCy model:

```
python -m spacy download en_core_web_sm
```


---

## Cloud LLM Setup (Ollama Cloud)

Create `.env` file:

```
OLLAMA_API_KEY=your_api_key_here
```

The system connects to:

[https://ollama.com](https://ollama.com)


Supported example models:

- meta-llama/llama-3-8b-instruct
- mistralai/mistral-7b-instruct
- gpt-oss models (if enabled)

---

## Dataset Setup (Synthea)

Download synthetic patient dataset from:

[synthea](https://synthea.mitre.org/downloads)

Extract CSV files into:

```
data/synthea/
```


Minimum required files:

- patients.csv
- conditions.csv
- observations.csv
- encounters.csv

These synthetic records avoid privacy concerns.

---

## Build RAG Dataset

Generate vector database from Synthea:

```
python src/rag/build_rag_dataset.py
```


This will:

- Process patient data
- Create embeddings
- Store in ChromaDB vectorstore

---

## Running the Reasoning Pipeline

```
python run_pipeline.py
```


Output:

```
diagnostic_report.md
```


Contains:

- Ranked diagnostic hypotheses
- Multi-agent reasoning traces
- Retrieved clinical evidence

---

## Running the User Interface

Start the Streamlit UI:

```
streamlit run app.py
```

Open browser:

[localhost](http://localhost:8501)

Users can:

- Paste clinical history
- Trigger AGI analysis
- View diagnostic insights

---

## How the AGI System Works

1. Synthetic patient data ingestion
2. Timeline construction
3. RAG retrieval from vector DB
4. Specialist agent analysis:
   - Cardiology
   - Neurology
   - Genetics
   - Pediatrics
5. Skeptic agent critique
6. Orchestrator synthesis
7. Explainable diagnostic output

---

## AGI Motivation

Unlike narrow AI, this system demonstrates:

- Cross-domain reasoning
- Longitudinal memory over patient history
- Tool-augmented knowledge retrieval
- Multi-agent collaboration
- Self-critical reasoning
- Explainable outputs

---

## Troubleshooting

### Encoding Errors

Always use:

```
encoding="utf-8"
```


when writing files.

---

### ChromaDB Issues

```
pip install --upgrade chromadb
```

---

### Missing Dataset Files

Ensure CSV files exist in:

```
data/synthea/
```

---

### Streamlit Not Found

```
pip install streamlit
```

---

## Future Improvements

- Real OMIM / PubMed integration
- Timeline visualization UI
- Evaluation benchmarks
- Better medical entity normalization
- Deployment as web application
- Advanced multi-agent coordination

---

## Disclaimer

This system is for academic research only.
It does not provide medical advice or diagnosis
and must not be used in clinical decision-making.

---



