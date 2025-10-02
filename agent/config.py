"""
Configuration management for Accessibility CLI Agent
"""

import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class AgentConfig:
    """Configuration for the CLI agent"""

    def __init__(self):
        # Anthropic API
        self.anthropic_api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
        if not self.anthropic_api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment")

        # Model configuration
        self.model: str = os.getenv("AGENT_MODEL", "claude-3-5-sonnet-20241022")
        self.max_tokens: int = int(os.getenv("AGENT_MAX_TOKENS", "4096"))
        self.temperature: float = float(os.getenv("AGENT_TEMPERATURE", "0.7"))

        # MCP Server configuration
        self.mcp_server_host: str = os.getenv("MCP_SERVER_HOST", "localhost")
        self.mcp_server_port: int = int(os.getenv("MCP_SERVER_PORT", "3000"))
        self.mcp_server_command: list = self._get_mcp_server_command()

        # CLI configuration
        self.cli_history_file: Path = Path.home() / ".accessibility_agent_history"
        self.output_dir: Path = Path(os.getenv("OUTPUT_DIR", "./reports"))
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Browser configuration
        self.headless_browser: bool = os.getenv("HEADLESS_BROWSER", "true").lower() == "true"
        self.browser_timeout: int = int(os.getenv("BROWSER_TIMEOUT", "30000"))

        # Tool configurations
        self.tools_config = self._get_tools_config()

    def _get_tools_config(self) -> dict:
        """Get configuration for all accessibility testing tools"""
        return {
            "axe-core": {
                "enabled": True,
                "name": "axe DevTools",
                "description": "Industry-standard accessibility testing engine with 90+ rules",
                "type": "automated",
                "requires_api_key": False,
                "requires_installation": False,
                "cdn_url": "https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.8.2/axe.min.js"
            },
            "wave": {
                "enabled": os.getenv("WAVE_ENABLED", "true").lower() == "true",
                "name": "WAVE by WebAIM",
                "description": "Visual accessibility evaluation with detailed feedback",
                "type": "automated + visual",
                "requires_api_key": True,
                "api_key": os.getenv("WAVE_API_KEY", "4p4Jstyu5850"),
                "api_url": "https://wave.webaim.org/api/request",
                "free_tier": True,
                "requires_installation": False
            },
            "lighthouse": {
                "enabled": os.getenv("LIGHTHOUSE_ENABLED", "true").lower() == "true",
                "name": "Lighthouse by Google",
                "description": "Comprehensive web quality auditing (performance + accessibility)",
                "type": "automated audit",
                "requires_api_key": False,
                "requires_installation": True,
                "install_command": "npm install -g lighthouse",
                "dependencies": ["Node.js", "Chrome/Chromium"]
            },
            "pa11y": {
                "enabled": os.getenv("PA11Y_ENABLED", "false").lower() == "true",
                "name": "Pa11y",
                "description": "Command-line accessibility testing with HTML CodeSniffer",
                "type": "automated CLI",
                "requires_api_key": False,
                "requires_installation": True,
                "install_command": "npm install -g pa11y",
                "dependencies": ["Node.js"]
            },
            "accessibility_insights": {
                "enabled": True,
                "name": "Accessibility Insights by Microsoft",
                "description": "Enterprise-grade testing with automated, assisted, and manual modes",
                "type": "automated + assisted + manual",
                "requires_api_key": False,
                "requires_installation": False,
                "powered_by": "axe-core"
            }
        }

    def _get_mcp_server_command(self) -> list:
        """Get command to start MCP server"""
        import sys
        project_root = Path(__file__).parent.parent
        server_script = project_root / "mcp_server" / "run_server.py"

        # Use the same Python interpreter that's running this script
        python_cmd = sys.executable

        return [python_cmd, str(server_script)]

    def validate(self) -> bool:
        """Validate configuration"""
        if not self.anthropic_api_key:
            return False
        return True


# Global config instance
config = AgentConfig()
