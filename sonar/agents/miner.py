from typing import Dict, Any, List
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from sonar.composio_layer import composio_layer
import json

from pydantic import BaseModel, Field

class ExtractedData(BaseModel):
    category: str = Field(..., description="Category of the SaaS application (e.g., CRM, Finance)")
    developer_access: str = Field(..., description="Self Serve, Contact Sales, or Partner Gated")
    authentication: List[str] = Field(..., description="Authentication methods (e.g., OAuth2, API Key, Basic)")
    api_types: List[str] = Field(..., description="Supported API types (e.g., REST, GraphQL)")
    api_surface: str = Field(..., description="API surface size (e.g., Small, Medium, Large)")
    buildability_verdict: str = Field(..., description="Verdict on if an agent toolkit can be built (e.g., Good, Difficult, Not Feasible)")
    buildability_blockers: List[str] = Field(default_factory=list, description="Any blockers like manual approval or missing docs")
    confidence_score: float = Field(..., description="A confidence score between 0 and 100 for these extracted details.")

class MinerAgent:
    def __init__(self, model_name: str = "gpt-4o-mini"):
        self.llm = ChatOpenAI(model=model_name, temperature=0.1)
        # Force the LLM to output our exact schema
        self.structured_llm = self.llm.with_structured_output(ExtractedData)

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Extract information from discovered documentation."""
        
        app_name = state.get("app_name", "Unknown")
        urls = state.get("discovered_urls", [])
        website = state.get("website", "")
        
        system_prompt = (
            "You are the Miner Agent. Your job is to extract structured information about a SaaS application's "
            "developer ecosystem. You must output JSON matching the required schema based on your knowledge of the app. "
            "Be highly accurate. If you don't know for sure, make the best educated guess based on industry standards for that specific app."
        )
        
        human_prompt = f"Analyze the SaaS application '{app_name}' ({website}) and extract its developer API capabilities, auth methods, and access models."
        
        try:
            result = self.structured_llm.invoke([
                SystemMessage(content=system_prompt),
                HumanMessage(content=human_prompt)
            ])
            extracted = result.model_dump()
        except Exception as e:
            print(f"[MinerAgent] Extraction error: {e}")
            extracted = {
                "category": "",
                "developer_access": "",
                "authentication": [],
                "api_types": [],
                "api_surface": "",
                "buildability_verdict": "",
                "buildability_blockers": [],
                "confidence_score": 0.0
            }
        
        return {
            **state,
            "extracted_data": {
                "category": extracted["category"],
                "developer_access": extracted["developer_access"],
                "authentication": extracted["authentication"],
                "api_types": extracted["api_types"],
                "api_surface": extracted["api_surface"],
                "buildability_verdict": extracted["buildability_verdict"],
                "buildability_blockers": extracted["buildability_blockers"]
            },
            "confidence": {
                "score": extracted["confidence_score"]
            }
        }
