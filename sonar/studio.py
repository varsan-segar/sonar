import json
import logging
from pathlib import Path
from typing import List, Dict, Any
from sonar.config import BASE_DIR

logger = logging.getLogger(__name__)

class Studio:
    def __init__(self):
        self.output_dir = BASE_DIR / "frontend" / "public" / "data"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.output_file = self.output_dir / "sonar_data.json"

    def generate_case_study_data(self, verified_records: List[Dict[str, Any]], pulse_analytics: Dict[str, Any]):
        """Combine records and analytics into a single payload for the Next.js frontend."""
        
        payload = {
            "metadata": {
                "generated_at": pulse_analytics.get("generated_at", ""),
                "total_apps": len(verified_records)
            },
            "analytics": pulse_analytics,
            "dataset": verified_records
        }
        
        try:
            with open(self.output_file, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2)
            logger.info(f"Successfully generated case study data at {self.output_file}")
        except Exception as e:
            logger.error(f"Failed to generate case study data: {e}")
