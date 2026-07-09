from typing import List, Dict, Any
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from sonar.composio_layer import composio_layer

class ScoutAgent:
    def __init__(self, model_name: str = "gpt-4o-mini"):
        self.llm = ChatOpenAI(model=model_name, temperature=0.2)
        # Bind Firecrawl tools
        self.tools = composio_layer.get_firecrawl_tools()
        if self.tools:
            self.llm_with_tools = self.llm.bind_tools(self.tools)
        else:
            self.llm_with_tools = self.llm

    def process(self, app_name: str, website: str) -> Dict[str, Any]:
        """Discover documentation for the application."""
        
        system_prompt = (
            "You are the Scout Agent for Sonar. Your objective is to discover official documentation, "
            "developer portals, API references, and GitHub repositories for SaaS applications.\n"
            "If web crawling tools are available, use them. If not, rely on your extensive training data "
            "to deduce the exact, real URL for the official API documentation of the requested SaaS product."
            "Do NOT hallucinate. Return only a clean, well-formed URL."
        )
        
        human_prompt = f"What is the official developer API documentation URL for {app_name} ({website})? Output ONLY the URL, nothing else."
        
        try:
            response = self.llm_with_tools.invoke([
                SystemMessage(content=system_prompt),
                HumanMessage(content=human_prompt)
            ])
            url = response.content.strip()
            discovered = [{"url": url, "title": f"{app_name} Developer Documentation"}] if url.startswith("http") else []
        except Exception as e:
            print(f"[ScoutAgent] Error: {e}")
            discovered = []
            
        return {
            "app_name": app_name,
            "website": website,
            "discovered_urls": discovered
        }
