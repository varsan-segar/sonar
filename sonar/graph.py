from typing import TypedDict, Dict, Any, List
from langgraph.graph import StateGraph, END
from sonar.agents.scout import ScoutAgent
from sonar.agents.miner import MinerAgent
from sonar.agents.anchor import AnchorAgent
from sonar.agents.sentinel import SentinelAgent
import logging

logger = logging.getLogger(__name__)

class SonarState(TypedDict):
    app_name: str
    website: str
    discovered_urls: List[Dict[str, str]]
    extracted_data: Dict[str, Any]
    evidence: List[Dict[str, Any]]
    verification: Dict[str, Any]
    confidence: Dict[str, Any]
    buildability: Dict[str, Any]

class SonarGraph:
    def __init__(self):
        self.scout = ScoutAgent()
        self.miner = MinerAgent()
        self.anchor = AnchorAgent()
        self.sentinel = SentinelAgent()
        
        self.workflow = StateGraph(SonarState)
        self._build_graph()

    def _build_graph(self):
        # Nodes
        self.workflow.add_node("scout", self._run_scout)
        self.workflow.add_node("miner", self._run_miner)
        self.workflow.add_node("anchor", self._run_anchor)
        self.workflow.add_node("sentinel", self._run_sentinel)

        # Edges
        self.workflow.set_entry_point("scout")
        self.workflow.add_edge("scout", "miner")
        self.workflow.add_edge("miner", "anchor")
        self.workflow.add_edge("anchor", "sentinel")
        self.workflow.add_edge("sentinel", END)
        
        self.app = self.workflow.compile()

    def _run_scout(self, state: SonarState):
        logger.info(f"[{state['app_name']}] Scout Agent exploring...")
        result = self.scout.process(state["app_name"], state["website"])
        return {"discovered_urls": result.get("discovered_urls", []), "metadata": result.get("metadata", {})}

    def _run_miner(self, state: SonarState):
        logger.info(f"[{state['app_name']}] Miner Agent extracting schema...")
        result = self.miner.process(state)
        return {"extracted_data": result["extracted_data"], "evidence": result["evidence"], "confidence": result["confidence"]}

    def _run_anchor(self, state: SonarState):
        logger.info(f"[{state['app_name']}] Anchor Agent linking evidence...")
        result = self.anchor.process(state)
        return {"evidence": result["evidence"]}

    def _run_sentinel(self, state: SonarState):
        logger.info(f"[{state['app_name']}] Sentinel Agent verifying data...")
        result = self.sentinel.process(state)
        return {"verification": result["verification"], "buildability": result["buildability"]}

    def process_application(self, app_name: str, website: str) -> Dict[str, Any]:
        initial_state = {
            "app_name": app_name,
            "website": website,
            "discovered_urls": [],
            "extracted_data": {},
            "evidence": [],
            "verification": {},
            "confidence": {},
            "buildability": {}
        }
        
        return self.app.invoke(initial_state)
