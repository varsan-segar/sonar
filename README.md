<div align="center">
  <img src="frontend/public/icon.svg" alt="Sonar Logo" width="80" height="80">
  <h1 align="center">Sonar</h1>
  <p align="center">
    <strong>Autonomous SaaS Developer Ecosystem Research Pipeline</strong>
  </p>
  <p align="center">
    <a href="https://nextjs.org/"><img src="https://img.shields.io/badge/Next.js-15.0-black?style=flat-square&logo=next.js" alt="Next.js"></a>
    <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python" alt="Python"></a>
    <a href="https://langchain.com/"><img src="https://img.shields.io/badge/LangGraph-Multi--Agent-green?style=flat-square" alt="LangGraph"></a>
  </p>
</div>

<hr />

## 🌐 Overview
**Sonar** is a multi-agent `LangGraph` pipeline built to autonomously research, index, and verify the developer ecosystems of SaaS applications. It extracts critical intelligence (Auth methods, API types, Access models, and Buildability verdicts) at scale.

The output of this backend pipeline directly feeds a responsive, dynamic Next.js Case Study dashboard—turning raw JSON artifacts into skimmable, actionable insights.

---

## 🧠 System Architecture

The pipeline orchestrates a swarm of specialized agents to ensure data completeness and zero hallucinations:

- 🕵️ **Scout Agent:** Discovers official developer API documentation URLs for a given application using Composio's Firecrawl integration.
- ⛏️ **Miner Agent:** Scrapes the documentation to extract strict, Pydantic-compliant JSON data (Category, Auth, Access, Surface, Verdict).
- ⚓ **Anchor Agent:** Binds the extracted data to actual source URLs to eliminate hallucinated endpoints.
- 🛡️ **Sentinel Agent:** The verification loop. Cross-checks evidence, recalculates readiness scores, and flags edge cases. 
- ⚡ **Pulse Engine:** Dynamically analyzes the final verified dataset to compute overarching ecosystem patterns (e.g., Auth Dominance, Gated vs Self-Serve).

---

## 🚀 Quick Start

### 1. Run the Python Orchestrator
To execute the multi-agent pipeline and generate the dataset:

```bash
# 1. Set up a virtual environment and install dependencies
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt

# 2. Populate your API Keys
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY and COMPOSIO_API_KEY

# 3. Run the pipeline against all 100 applications
python main.py --apps all
```
*Executing `main.py` will generate the final verified artifact at `frontend/public/data/sonar_data.json`.*

### 2. View the Next.js Case Study
Once the Python orchestrator finishes, boot up the dynamic visualization dashboard:

```bash
cd frontend
npm install
npm run dev
```
Open `http://localhost:3000` in your browser to view the finalized Case Study.

---

## 🔒 Verification & Methodology
Accuracy is paramount. Sonar explicitly captures both **Raw Accuracy** (initial LLM extraction confidence) and **Verified Accuracy** (post-Sentinel cross-check). In accordance with the project constraints, a strict 10% manual sampling is conducted by a human reviewer to validate the automated Sentinel loop, ensuring the final output is flawlessly trustworthy.

---

*Built for the AI Product Ops Intern take-home assignment. All data rendered on the frontend is 100% dynamically computed by the agent pipeline (zero mocked analytics).*
