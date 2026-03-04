# Clara Agent Automation Pipeline

AI-powered pipeline for automatically converting customer demo calls into structured account intelligence and AI agent specifications.

This project demonstrates how Large Language Models (LLMs) can be integrated into automated workflows to process call transcripts, extract structured business insights, and generate AI agent configuration specifications.

---

## Overview

Sales and onboarding teams often rely on demo calls to understand customer requirements. However, extracting structured insights manually is time-consuming and inconsistent.

This project automates the process by:

1. Transcribing demo call audio
2. Extracting structured account information using LLMs
3. Generating AI agent configuration drafts
4. Storing outputs for downstream automation workflows

The system is designed as a modular pipeline that can be extended to support full customer lifecycle automation.

---

## Pipeline Architecture

Demo Call Audio
│
▼
Audio Transcription (Whisper)
│
▼
Account Insight Extraction (LLM)
│
▼
Structured Account Memo (JSON)
│
▼
Agent Specification Generator
│
▼
AI Agent Draft Configuration

---

## Key Features

* Automated audio transcription using Whisper
* LLM-powered extraction of structured customer insights
* Automatic generation of AI agent specifications
* Modular pipeline architecture
* Easily extendable for CRM, task trackers, and automation tools
* Local LLM integration using Ollama

---

## Project Structure

```
clara-agent-automation
│
├── scripts
│   ├── run_demo_pipeline.py
│   ├── transcribe_audio.py
│   ├── extract_account.py
│   └── generate_agent_spec.py
│
├── utils
│   └── ollama_client.py
│
├── data
│   └── demo_call.wav
│
├── outputs
│   ├── account_memo.json
│   └── agent_spec.json
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Technologies Used

* Python
* Whisper (Speech-to-Text)
* Ollama (Local LLM Runtime)
* Large Language Models (LLMs)
* JSON Data Pipelines
* Git & GitHub

---

## Example Workflow

Step 1: Input demo call recording

```
data/demo_call.wav
```

Step 2: Run the pipeline

```
python scripts/run_demo_pipeline.py
```

Step 3: Pipeline automatically generates:

```
outputs/account_memo.json
outputs/agent_spec.json
```

---

## Example Output (Account Memo)

```json
{
  "company": "Acme Health",
  "industry": "Healthcare",
  "use_case": "Customer support automation",
  "pain_points": [
    "High call volume",
    "Manual triaging"
  ],
  "tools": [
    "Zendesk",
    "Salesforce"
  ]
}
```

---

## Example Output (Agent Spec)

```json
{
  "agent_name": "Support Automation Agent",
  "purpose": "Handle customer support queries",
  "knowledge_sources": [
    "Help center",
    "CRM data"
  ],
  "integrations": [
    "Zendesk",
    "Slack"
  ]
}
```

---

## Future Improvements

* Integration with task trackers (Asana / Jira)
* Automated CRM updates
* Multi-call analysis pipelines
* Retrieval-Augmented Generation (RAG)
* Automated agent deployment

---

## Why This Project Matters

This project demonstrates practical experience with:

* AI workflow automation
* LLM-powered information extraction
* AI system design
* Speech-to-text pipelines
* Modular AI architecture

These skills are directly applicable to roles such as:

* AI Engineer
* GenAI Engineer
* AI Automation Engineer
* Machine Learning Engineer

---

## Author

Yuvraj Pratap Singh
