from typing import Dict, Any, List
from datetime import datetime

class AnchorAgent:
    def __init__(self):
        pass

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Attach evidence to extracted claims."""
        
        extracted = state.get("extracted_data", {})
        urls = state.get("discovered_urls", [])
        
        evidence_list = []
        if urls:
            primary_url = urls[0]["url"]
            primary_title = urls[0].get("title", "Official Docs")
            for key, value in extracted.items():
                # We only bind the URL. We do NOT hallucinate excerpts or text.
                evidence_list.append({
                    "field": key,
                    "url": primary_url,
                    "title": primary_title,
                    "source_type": "Official Docs",
                    "retrieved_at": datetime.utcnow().isoformat() + "Z"
                })
            
        return {
            **state,
            "evidence": evidence_list
        }
