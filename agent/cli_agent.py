"""
CLI Agent with natural language understanding using Claude
"""

import asyncio
import json
import logging
from typing import Optional, Dict, Any, List
from datetime import datetime

from anthropic import Anthropic

from .config import config
from .mcp_client import get_mcp_client
from .formatters import format_scan_result, format_report

logger = logging.getLogger(__name__)


class AccessibilityAgent:
    """AI agent for accessibility testing via natural language"""

    def __init__(self):
        self.client = Anthropic(api_key=config.anthropic_api_key)
        self.mcp_client = None
        self.conversation_history = []

    async def initialize(self):
        """Initialize the agent and connect to MCP server"""
        logger.info("Initializing Accessibility Agent...")

        # Connect to MCP server
        from .mcp_client import MCPClient
        self.mcp_client = MCPClient()
        await self.mcp_client.connect()

        logger.info("Agent initialized successfully")

    async def shutdown(self):
        """Shutdown the agent"""
        if self.mcp_client:
            await self.mcp_client.disconnect()

    def _build_system_prompt(self) -> str:
        """Build system prompt for Claude"""
        tools_info = "\n".join([
            f"- {tool['name']}: {tool['description']}"
            for tool in self.mcp_client.get_available_tools()
        ])

        return f"""You are an accessibility testing assistant specializing in WCAG 2.2 compliance.

You have access to the following tools via MCP:
{tools_info}

Your role:
1. Understand user requests about accessibility testing
2. Select the appropriate tool(s) to use
3. Execute the tools with correct parameters
4. Interpret the results and provide clear, actionable feedback
5. Explain issues in user-friendly language

Key capabilities:
- Scan websites for accessibility issues
- Check specific WCAG guidelines (text alternatives, keyboard access, color contrast, navigation)
- Generate comprehensive reports in multiple formats
- Explain WCAG violations and how to fix them

WCAG Levels:
- Level A: Minimum compliance (essential)
- Level AA: Standard compliance (recommended)
- Level AAA: Enhanced compliance (best practice)

When a user asks to scan or check accessibility:
1. Determine which tool(s) to use
2. Extract URL or HTML content from the request
3. Determine WCAG level (default to AA if not specified)
4. Call the appropriate tool(s)
5. Present results clearly with:
   - Summary of issues found
   - Impact levels (critical/serious/moderate/minor)
   - Top violations
   - Actionable recommendations

Be conversational, helpful, and educational. Explain accessibility concepts when relevant."""

    def _interpret_prompt(self, user_prompt: str) -> Dict[str, Any]:
        """
        Interpret user prompt to determine tool and arguments

        This is a simple rule-based interpreter. In production,
        you could use Claude's function calling or more sophisticated NLU.
        """
        prompt_lower = user_prompt.lower()

        # Default parameters
        result = {
            "tool": None,
            "arguments": {
                "level": "AA"
            }
        }

        # Extract URL if present - enhanced pattern matching
        import re
        
        # First try full URLs with protocol
        url_match = re.search(r'https?://[^\s]+', user_prompt)
        if url_match:
            result["arguments"]["url"] = url_match.group(0)
        else:
            # Try domain patterns without protocol
            domain_patterns = [
                r'\b([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b',  # Standard domains
                r'\b[a-zA-Z0-9-]+\.(com|org|net|edu|gov|co\.uk|io|app)\b',  # Common TLDs
                r'\blocalhost(:[0-9]+)?\b',  # Localhost
                r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}(:[0-9]+)?\b'  # IP addresses
            ]
            
            for pattern in domain_patterns:
                domain_match = re.search(pattern, user_prompt, re.IGNORECASE)
                if domain_match:
                    domain = domain_match.group(0)
                    # Add https:// prefix if not present
                    if not domain.startswith(('http://', 'https://')):
                        domain = f"https://{domain}"
                    result["arguments"]["url"] = domain
                    break

        # Determine WCAG level
        if "level a" in prompt_lower or "wcag a" in prompt_lower:
            result["arguments"]["level"] = "A"
        elif "level aa" in prompt_lower or "wcag aa" in prompt_lower:
            result["arguments"]["level"] = "AA"
        elif "level aaa" in prompt_lower or "wcag aaa" in prompt_lower:
            result["arguments"]["level"] = "AAA"

        # Determine tool based on keywords with typo tolerance
        accessibility_keywords = ["accessibility", "accessiblity", "accessibilty", "a11y", "access"]
        keyboard_keywords = ["keyboard", "keyborad", "tab", "focus", "navigation", "nav"]
        contrast_keywords = ["contrast", "color", "colour", "distinguish", "visual"]
        text_alt_keywords = ["alt text", "alt attribute", "image", "text alternative", "alternative"]
        structure_keywords = ["heading", "landmark", "structure", "navigable", "nav", "navigation"]
        report_keywords = ["report", "comprehensive", "full scan", "complete", "audit"]

        if any(word in prompt_lower for word in report_keywords):
            result["tool"] = "generate_accessibility_report"
            result["arguments"]["scan_types"] = ["all"]

            # Determine format
            if "markdown" in prompt_lower or ".md" in prompt_lower:
                result["arguments"]["format"] = "markdown"
            elif "html" in prompt_lower or ".html" in prompt_lower:
                result["arguments"]["format"] = "html"
            else:
                result["arguments"]["format"] = "json"

        elif any(word in prompt_lower for word in text_alt_keywords):
            result["tool"] = "scan_text_alternatives"

        elif any(word in prompt_lower for word in keyboard_keywords):
            result["tool"] = "scan_keyboard_accessible"

        elif any(word in prompt_lower for word in contrast_keywords):
            result["tool"] = "scan_distinguishable"

        elif any(word in prompt_lower for word in structure_keywords):
            result["tool"] = "scan_navigable"

        elif any(word in prompt_lower for word in accessibility_keywords):
            # General accessibility check - default to comprehensive report
            result["tool"] = "generate_accessibility_report"
            result["arguments"]["scan_types"] = ["all"]
            result["arguments"]["format"] = "json"

        else:
            # Default to comprehensive report if unclear
            result["tool"] = "generate_accessibility_report"
            result["arguments"]["scan_types"] = ["all"]
            result["arguments"]["format"] = "json"

        return result

    async def process_prompt(self, user_prompt: str) -> str:
        """
        Process user prompt and return response

        Args:
            user_prompt: User's natural language request

        Returns:
            Agent's response
        """
        try:
            logger.info(f"🔍 DEBUG: Processing prompt: '{user_prompt}'")

            # Interpret the prompt
            logger.info("📝 DEBUG: Interpreting prompt...")
            interpretation = self._interpret_prompt(user_prompt)
            logger.info(f"✅ DEBUG: Interpretation result: {interpretation}")

            if not interpretation["tool"]:
                logger.warning("❌ DEBUG: No tool selected")
                return "I'm not sure what you'd like me to check. Try asking me to:\n" \
                       "- Check accessibility for [URL]\n" \
                       "- Scan [URL] for keyboard issues\n" \
                       "- Generate a WCAG report for [URL]\n" \
                       "- Check color contrast on [URL]\n" \
                       "- Test text alternatives for [URL]"

            if "url" not in interpretation["arguments"]:
                logger.warning("❌ DEBUG: No URL found in arguments")
                return "Please provide a URL to scan. For example:\n" \
                       "- Check accessibility for google.com\n" \
                       "- Scan https://example.com\n" \
                       "- Test github.com for WCAG issues"

            # Call the tool
            tool_name = interpretation["tool"]
            arguments = interpretation["arguments"]

            logger.info(f"🔧 DEBUG: About to call tool: {tool_name}")
            logger.info(f"📊 DEBUG: Arguments: {arguments}")
            
            # Check MCP client status
            if not self.mcp_client:
                logger.error("❌ DEBUG: MCP client is None!")
                return "❌ Internal Error: MCP client not initialized"
            
            if not self.mcp_client.session:
                logger.error("❌ DEBUG: MCP session is None!")
                return "❌ Internal Error: MCP session not connected"
            
            logger.info("✅ DEBUG: MCP client and session are ready")
            
            # Show what we're doing
            url = arguments["url"]
            tool_descriptions = {
                "scan_text_alternatives": "Checking text alternatives (alt text, labels)...",
                "scan_keyboard_accessible": "Testing keyboard accessibility...",
                "scan_distinguishable": "Analyzing color contrast and visual elements...",
                "scan_navigable": "Examining page structure and navigation...",
                "generate_accessibility_report": "Running comprehensive accessibility scan..."
            }
            
            status_msg = tool_descriptions.get(tool_name, "Scanning accessibility...")
            logger.info(f"� DEBUG: {status_msg} for {url}")
            
            logger.info(f"🔌 DEBUG: Calling MCP tool now...")
            result = await self.mcp_client.call_tool(tool_name, arguments)
            
            logger.info(f"✅ DEBUG: Tool call completed! Result type: {type(result)}")
            if isinstance(result, str):
                logger.info(f"📄 DEBUG: Result preview: {result[:200]}...")
            else:
                logger.info(f"📊 DEBUG: Result: {result}")

            # Format the response
            logger.info("🎨 DEBUG: Formatting response...")
            if tool_name == "generate_accessibility_report":
                formatted_result = format_report(result, arguments.get("format", "json"))
            else:
                formatted_result = format_scan_result(result, tool_name)
            
            logger.info("✅ DEBUG: Response formatted successfully")
            return formatted_result

            # Format the response
            if tool_name == "generate_accessibility_report":
                return format_report(result, arguments.get("format", "json"))
            else:
                return format_scan_result(result, tool_name)

        except Exception as e:
            logger.error(f"Error processing prompt: {e}", exc_info=True)
            error_msg = str(e)
            
            # Provide helpful error messages
            if "connection" in error_msg.lower():
                return f"❌ Connection Error: Unable to reach the website.\n" \
                       f"Please check:\n" \
                       f"- URL is correct: {arguments.get('url', 'N/A')}\n" \
                       f"- Internet connection is working\n" \
                       f"- Website is accessible"
            elif "timeout" in error_msg.lower():
                return f"❌ Timeout Error: Website took too long to respond.\n" \
                       f"Please try again or check if the website is slow."
            else:
                return f"❌ Error: {error_msg}\n\nPlease try again or rephrase your request."

    async def chat(self, user_message: str) -> str:
        """
        Chat interface for conversational interaction

        Args:
            user_message: User's message

        Returns:
            Agent's response
        """
        # Add to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Process the prompt
        response = await self.process_prompt(user_message)

        # Add response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": response
        })

        return response

    def get_help(self) -> str:
        """Get help message"""
        return """
╔══════════════════════════════════════════════════════════════════╗
║         Accessibility CLI Agent - Help                           ║
╚══════════════════════════════════════════════════════════════════╝

USAGE:
  Simply type natural language requests to test accessibility.

EXAMPLE PROMPTS:
  • Check accessibility for https://example.com
  • Scan https://mysite.com for keyboard navigation issues
  • Generate a WCAG 2.2 Level AA report for https://example.com
  • Check color contrast on https://mysite.com
  • Test text alternatives for https://example.com

WCAG LEVELS:
  • Level A   - Minimum compliance (essential)
  • Level AA  - Standard compliance (recommended) [default]
  • Level AAA - Enhanced compliance (best practice)

OUTPUT FORMATS:
  • JSON     - Structured data [default]
  • Markdown - Human-readable report
  • HTML     - Styled visual report

AVAILABLE CHECKS:
  ✓ Text Alternatives (alt text, labels, ARIA)
  ✓ Keyboard Accessibility (focus, tab order)
  ✓ Color Contrast (4.5:1 for AA, 7:1 for AAA)
  ✓ Navigation (headings, landmarks, structure)
  ✓ Comprehensive Reports (all checks combined)

SPECIAL COMMANDS:
  help    - Show this help message
  tools   - List available tools
  exit    - Exit the agent

EXAMPLES:
  > Check accessibility for https://example.com
  > Generate markdown report for https://mysite.com
  > Scan https://example.com for WCAG AAA violations
"""

    def list_tools(self) -> str:
        """List available MCP tools"""
        tools = self.mcp_client.get_available_tools()

        output = "\n╔══════════════════════════════════════════════════════════════════╗\n"
        output += "║         Available Tools                                          ║\n"
        output += "╚══════════════════════════════════════════════════════════════════╝\n\n"

        for i, tool in enumerate(tools, 1):
            output += f"{i}. {tool['name']}\n"
            output += f"   {tool['description']}\n\n"

        return output
