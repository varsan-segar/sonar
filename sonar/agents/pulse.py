from typing import List, Dict, Any

from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
import json

class Insight(BaseModel):
    title: str = Field(..., description="Short title for the pattern")
    observation: str = Field(..., description="The observed pattern (e.g., Which auth dominates, Self-serve vs Gated categories)")
    recommendation: str = Field(..., description="Actionable recommendation based on the observation")

class InsightsOutput(BaseModel):
    insights: List[Insight]

class PulseAgent:
    def __init__(self, model_name: str = "gpt-4o-mini"):
        self.llm = ChatOpenAI(model=model_name, temperature=0.3)
        self.structured_llm = self.llm.with_structured_output(InsightsOutput)

    def process(self, verified_records: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Compute aggregate analytics and use LLM to find patterns."""
        
        total_apps = len(verified_records)
        auth_methods = {}
        api_types = {}
        
        for record in verified_records:
            auths = record.get("extracted_data", {}).get("authentication", [])
            for a in auths:
                auth_methods[a] = auth_methods.get(a, 0) + 1
                
            apis = record.get("extracted_data", {}).get("api_types", [])
            for a in apis:
                api_types[a] = api_types.get(a, 0) + 1
                
        # Generate dynamic insights based on the dataset
        if total_apps > 0:
            system_prompt = (
                "You are the Pulse Agent. Your job is to analyze a dataset of SaaS application research and identify clear patterns. "
                "Output exactly 5 or 6 critical insights. You MUST include insights addressing the following: "
                "1) Which auth dominates, 2) Which categories are self-serve vs gated, 3) The most common blockers, 4) Where the easy wins are versus what needs outreach. "
                "Finally, provide 1 or 2 novel, unexpected patterns you discover in the dataset. Keep observations concise."
            )
            human_prompt = f"Analyze this dataset and provide patterns: {json.dumps(verified_records)}"
            
            try:
                result = self.structured_llm.invoke([
                    SystemMessage(content=system_prompt),
                    HumanMessage(content=human_prompt)
                ])
                insights = [i.model_dump() for i in result.insights]
            except Exception as e:
                print(f"[PulseAgent] Error generating insights: {e}")
                insights = []
                
            verified = sum(1 for r in verified_records if r.get("verification", {}).get("status") == "PASS")
            verified_accuracy_val = (verified / total_apps) * 100
            
            # Compute raw accuracy as the average base confidence score before Sentinel overrides
            avg_confidence = sum(r.get("confidence", {}).get("score", 0) for r in verified_records) / total_apps
            raw_accuracy = f"{avg_confidence:.1f}%"
            verified_accuracy = f"{verified_accuracy_val:.1f}%"
            
            # Extract real event logs from reasoning or missing evidence
            event_logs = []
            for r in verified_records:
                app_name = r.get("app_name", "App")
                
                status = r.get("verification", {}).get("status")
                score = r.get("buildability", {}).get("score", 100)
                reason = r.get("buildability", {}).get("reasoning", "")
                
                if status == "FAIL" or score < 100:
                    event_logs.append({
                        "stage": "Sentinel_Correction",
                        "log": f"[{app_name}] {reason}"
                    })
                elif not r.get("evidence"):
                    event_logs.append({
                        "stage": "Initial_Pass_Errors",
                        "log": f"[{app_name}] Miner agent failed to locate concrete source evidence."
                    })
                    
        else:
            insights = []
            raw_accuracy = "0.0%"
            verified_accuracy = "0.0%"
            event_logs = []

        return {
            "total_applications": total_apps,
            "authentication_distribution": auth_methods,
            "api_distribution": api_types,
            "insights": insights,
            "raw_accuracy": raw_accuracy,
            "verified_accuracy": verified_accuracy,
            "event_logs": event_logs
        }
