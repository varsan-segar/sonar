import json
import logging
from pathlib import Path
from typing import Dict, Any, List
from sonar.config import PROCESSED_DATA_DIR, VERIFIED_DATA_DIR

logger = logging.getLogger(__name__)

class KnowledgeStore:
    def __init__(self):
        pass

    def save_processed(self, app_id: str, data: Dict[str, Any]):
        """Save raw processed output before human audit."""
        path = PROCESSED_DATA_DIR / f"{app_id}.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
            
    def save_verified(self, app_id: str, data: Dict[str, Any]):
        """Save fully verified and audited output."""
        path = VERIFIED_DATA_DIR / f"{app_id}.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def load_all_verified(self) -> List[Dict[str, Any]]:
        """Load all verified records for analytics."""
        records = []
        for file_path in VERIFIED_DATA_DIR.glob("*.json"):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    records.append(json.load(f))
            except Exception as e:
                logger.error(f"Error loading {file_path}: {e}")
        return records
