# AGI-Inspired Cross-Specialty Reasoning System for Rare Disease Diagnosis

## Overview

This project implements an AGI-inspired, multi-agent medical reasoning system designed to reduce the Diagnostic Odyssey faced by patients with rare genetic diseases. The system runs fully locally using open-source Large Language Models (LLMs), a Retrieval-Augmented Generation (RAG) pipeline, and an agentic reasoning workflow.

The system demonstrates cross-specialty reasoning, long-term temporal memory over patient history, tool-augmented reasoning using medical knowledge sources, and explainable diagnostic hypotheses. It is intended strictly for academic and research purposes.

---

## System Requirements

### Hardware Requirements

* Laptop or desktop computer (tested on Dell Inspiron class machines)
* Minimum 8 GB RAM (16 GB recommended)
* At least 15 GB free disk space
* GPU optional; CPU-only execution supported

### Software Requirements

* Python 3.10 or higher
* Ollama (local LLM runtime)
* Internet connection for initial downloads

---

## Project Structure

```
agi-med/
│
├── src/
│   ├── ingestion/
│   ├── timeline/
│   ├── rag/
│   ├── agents/
│   ├── orchestrator/
│   ├── react_loop/
│   ├── synthesis/
│   └── output/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── vectorstore/
│
├── docs/
├── requirements.txt
├── run_pipeline.py
├── TODO.md
└── README.md
```

---

## Creating and Activating Python Virtual Environment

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

Verify the environment:

```
python --version
```

---

## Installing Python Dependencies

Ensure the `requirements.txt` file is present in the project root and run:

```
pip install --upgrade pip
pip install -r requirements.txt
```

Optional spaCy language model installation:

```
python -m spacy download en_core_web_sm
```

---

## Installing Ollama

Ollama is used to run open-source Large Language Models locally.

1. Visit [https://ollama.com/download](https://ollama.com/download)
2. Download and install the appropriate version for your operating system
3. Restart the terminal after installation

Verify installation:

```
ollama --version
```

---

## Downloading LLM Models Using Ollama

### Recommended Model

* Llama 3 8B (primary reasoning and orchestration model)

Pull the model locally:

```
ollama pull llama3:8b
```

Optional lightweight model:

```
ollama pull mistral:7b
```

Verify downloaded models:

```
ollama list
```

---

## Testing LLM Locally

Run the model interactively:

```
ollama run llama3:8b
```

Test prompt:

```
Explain how seizures and cardiac arrhythmia can be genetically related.
```

A meaningful response confirms successful setup.

---

## Dataset Setup

### Synthetic Patient Data

Edit or verify the following file:

```
data/raw/patient_notes.txt
```

Example content:

```
Patient developed hypotonia and skin rash at age 2.
At age 4, recurrent seizures were observed.
At age 6, ECG revealed cardiac arrhythmia.
Family history includes sudden cardiac death in a maternal uncle.
```

This dataset is synthetic and safe for academic use.

---

## Running the Project

From the project root directory, execute:

```
python run_pipeline.py
```

Expected output:

* End-to-end reasoning pipeline execution
* Generation of a diagnostic report file named `diagnostic_report.md`

---

## Output Description

The generated diagnostic report includes:

* Ranked diagnostic hypotheses
* Reasoning trace across multiple specialist agents
* Evidence retrieved from the RAG knowledge base
* Explainable, transparent decision support

The system functions strictly as a decision-support tool and does not provide autonomous medical diagnosis.

---

## AGI Justification

The system is AGI-inspired rather than narrow AI because it demonstrates:

* Cross-domain reasoning across medical specialties
* Long-term memory over multi-year patient timelines
* Tool use through Retrieval-Augmented Generation
* Autonomous hypothesis refinement using a ReAct reasoning loop
* Self-critique via a Skeptic (Red-Team) agent
* Human-in-the-loop oversight for safety and alignment

---

## Common Issues and Troubleshooting

### Ollama Not Responding

* Restart the terminal
* Ensure the Ollama service is running
* Retry `ollama run llama3:8b`

### ChromaDB Errors

```
pip install --upgrade chromadb
```

### spaCy Model Missing

```
python -m spacy download en_core_web_sm
```

---

## Future Extensions

* Add Cardiology and Genetics specialist agents
* Replace manual reasoning loops with LangGraph state machines
* Integrate real OMIM and PubMed datasets
* Add quantitative evaluation metrics
* Build a simple user interface for clinicians

---

## Disclaimer

This project is for academic and research purposes only. It does not provide medical advice and must not be used in real-world clinical settings.

---

End of README Document
