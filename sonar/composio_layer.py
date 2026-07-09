import os
from typing import List, Dict, Any, Optional
from composio_langgraph import ComposioToolSet, Action, App
import logging

logger = logging.getLogger(__name__)

class ComposioLayer:
    def __init__(self):
        self.api_key = os.getenv("COMPOSIO_API_KEY")
        if not self.api_key:
            logger.warning("COMPOSIO_API_KEY is not set. Composio tools will not work.")
        
        # Initialize ComposioToolSet
        self.toolset = ComposioToolSet(api_key=self.api_key) if self.api_key else None

    def get_firecrawl_tools(self) -> List[Any]:
        """Fetch Firecrawl tools for web scraping."""
        if not self.toolset:
            return []
        
        try:
            return self.toolset.get_actions(
                actions=[
                    Action.FIRECRAWL_CRAWL,
                    Action.FIRECRAWL_SCRAPE,
                ]
            )
        except Exception as e:
            logger.error(f"Error fetching Firecrawl tools: {e}")
            return []

    def discover_app_tools(self, app_name: str) -> List[Any]:
        """Discover tools available for a specific application."""
        if not self.toolset:
            return []
        
        # Map app name to Composio App Enum if possible, otherwise use search
        # This is a simplified version; in production, you'd map standard app names to Composio App ENUMs.
        try:
            # We attempt to find tools for the given app. 
            # In a real scenario we'd do: App.GITHUB, App.SLACK, etc.
            # Here we just return an empty list if it's not a direct match to prevent crashing.
            formatted_app_name = app_name.upper().replace(" ", "_")
            if hasattr(App, formatted_app_name):
                app_enum = getattr(App, formatted_app_name)
                return self.toolset.get_tools(apps=[app_enum])
        except Exception as e:
            logger.warning(f"Could not discover tools for {app_name}: {e}")
        
        return []

    def check_mcp_availability(self, app_name: str) -> bool:
        """Check if Composio has an MCP integration or toolkit for the app."""
        if not self.toolset:
            return False
        
        formatted_app_name = app_name.upper().replace(" ", "_")
        return hasattr(App, formatted_app_name)

    def scrape_documentation(self, url: str) -> str:
        """Helper to scrape documentation directly if needed outside of LangGraph agent."""
        if not self.toolset:
            return ""
        
        # Using proxy execute or executing the tool directly. 
        # Typically the agent calls the tool, but this is a direct helper.
        try:
            res = self.toolset.execute_action(
                action=Action.FIRECRAWL_SCRAPE,
                params={"url": url}
            )
            return str(res)
        except Exception as e:
            logger.error(f"Failed to scrape {url}: {e}")
            return ""

# Singleton instance for the app
composio_layer = ComposioLayer()
