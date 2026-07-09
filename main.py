import json
import logging
import argparse
from pathlib import Path
from typing import List, Dict, Any

from dotenv import load_dotenv
load_dotenv()

from sonar.graph import SonarGraph
from sonar.store import KnowledgeStore
from sonar.agents.pulse import PulseAgent
from sonar.studio import Studio
from sonar.config import BASE_DIR

# Configure clean logging
logging.basicConfig(level=logging.WARNING, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Ensure all our custom agents log at INFO level
logging.getLogger("sonar").setLevel(logging.INFO)

# Suppress external library noise
logging.getLogger("composio").setLevel(logging.ERROR)
logging.getLogger("httpx").setLevel(logging.WARNING)

def load_dataset(limit: int = 0) -> List[Dict[str, str]]:
    dataset_path = BASE_DIR / "data" / "dataset.json"
    with open(dataset_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if limit > 0:
        return data[:limit]
    return data

def main():
    parser = argparse.ArgumentParser(description="Booting Sonar Multi-Agent Pipeline...")
    parser.add_argument("--apps", type=str, default="3", help="Number of apps to process, or 'all'")
    args = parser.parse_args()

    limit = 0 if args.apps.lower() == "all" else int(args.apps)
    dataset = load_dataset(limit)
    
    logger.info(f"Starting Sonar pipeline for {len(dataset)} applications...")
    
    # Initialize components
    orchestrator = SonarGraph()
    store = KnowledgeStore()
    pulse = PulseAgent()
    studio = Studio()

    verified_records = []

    # 1. Process each application (Scout -> Miner -> Anchor -> Sentinel)
    for idx, app in enumerate(dataset, 1):
        app_name = app["name"]
        app_slug = app_name.lower().replace(" ", "-")
        logger.info("-" * 60)
        logger.info(f"[START] PROCESSING ({idx}/{len(dataset)}): {app_name}")
        
        try:
            # Run LangGraph pipeline
            result = orchestrator.process_application(app["name"], app["website"])
            
            # Save raw processed state
            store.save_processed(app_slug, result)
            
            # Save verified record (No mock audit simulation)
            store.save_verified(app_slug, result)
            verified_records.append(result)
            
            logger.info(f"[SUCCESS] DONE: {app_name} successfully verified.")
            
        except Exception as e:
            logger.error(f"[FAILED] ERROR processing {app_name}: {e}")

    # 2. Run Pulse (Analytics & Insights)
    logger.info("Running Pulse Analytics...")
    pulse_analytics = pulse.process(verified_records)

    # 3. Generate Final JSON for Frontend
    logger.info("Generating Case Study Output...")
    studio.generate_case_study_data(verified_records, pulse_analytics)
    
    logger.info("Sonar pipeline completed successfully.")

if __name__ == "__main__":
    main()
