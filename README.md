# Sonar: Autonomous SaaS Research Pipeline

Sonar is a multi-agent LangGraph pipeline built for Composio to autonomously research, index, and verify the developer ecosystems of SaaS applications (Auth methods, API types, Access models, and Buildability verdicts). 

The output of this backend pipeline directly feeds a responsive, dynamic Next.js Case Study dashboard.

## System Architecture

The pipeline orchestrates four specialized agents to ensure data completeness and verification accuracy:
1. **Scout Agent:** Discovers official developer API documentation URLs for a given application.
2. **Miner Agent:** Scrapes the documentation to extract strict schema-compliant JSON data (Category, Auth, Access, Surface, Verdict).
3. **Anchor Agent:** Binds the extracted data to actual source URLs to eliminate hallucinated endpoints.
4. **Sentinel Agent:** The verification loop. Cross-checks evidence, deducts readiness scores for missing auth/API schemas, and flags edge cases. 
5. **Pulse Engine:** Dynamically analyzes the final verified dataset to compute pipeline accuracy metrics and overarching ecosystem patterns (e.g., Auth Dominance).

## Quick Start

### 1. Run the Python Backend Pipeline
To execute the multi-agent pipeline and generate the dataset:

```bash
# Set up a virtual environment and install dependencies
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt

# Populate your API Keys
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY and FIRECRAWL_API_KEY

# Run the pipeline (defaults to a subset of apps for speed)
python main.py

# Run the pipeline against all applications in data/dataset.json
python main.py --apps all
```

*Executing `main.py` will generate the final artifact at `frontend/public/data/atlas_data.json`.*

### 2. View the Next.js Case Study
To visualize the generated JSON dataset and computed patterns via the dashboard:

```bash
cd frontend
npm install
npm run dev
```

Navigate to `http://localhost:3000` to view the fully dynamic HTML Case Study. 

---

*Built for the AI Product Ops Intern take-home assignment. All data rendered on the frontend is 100% dynamically computed by the agent pipeline (zero mocked analytics).*
