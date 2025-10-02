"""
MCP Client for connecting to the Accessibility MCP Server
"""

import asyncio
import json
import logging
from typing import Any, Dict, Optional, List
from contextlib import asynccontextmanager

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from .config import config

logger = logging.getLogger(__name__)


class MCPClient:
    """Client for interacting with the Accessibility MCP Server"""

    def __init__(self):
        self.session: Optional[ClientSession] = None
        self.tools: List[Dict[str, Any]] = []
        self._stdio_context = None
        self._session_context = None

    async def connect(self):
        """Connect to the MCP server"""
        try:
            logger.info("Connecting to MCP server...")

            # Server parameters
            server_params = StdioServerParameters(
                command=config.mcp_server_command[0],
                args=config.mcp_server_command[1:],
                env=None
            )

            # Create stdio client context
            self._stdio_context = stdio_client(server_params)
            read_stream, write_stream = await self._stdio_context.__aenter__()
            logger.info("Connected to MCP server via stdio")

            # Create and enter session context
            self._session_context = ClientSession(read_stream, write_stream)
            self.session = await self._session_context.__aenter__()
            logger.info("Session context entered, initializing...")

            # Initialize session
            init_result = await self.session.initialize()
            logger.info(f"Session initialized: {init_result.serverInfo}")

            # List available tools
            tools_response = await self.session.list_tools()
            self.tools = [
                {
                    "name": tool.name,
                    "description": tool.description,
                    "input_schema": tool.inputSchema
                }
                for tool in tools_response.tools
            ]

            logger.info(f"Connected to MCP server. Found {len(self.tools)} tools.")

        except Exception as e:
            logger.error(f"Failed to connect to MCP server: {e}", exc_info=True)
            # Clean up on error
            await self.disconnect()
            raise

    async def disconnect(self):
        """Disconnect from MCP server"""
        logger.info("Disconnecting from MCP server...")
        try:
            if self._session_context:
                await self._session_context.__aexit__(None, None, None)
                self._session_context = None
                self.session = None
        except Exception as e:
            logger.error(f"Error closing session: {e}")

        try:
            if self._stdio_context:
                await self._stdio_context.__aexit__(None, None, None)
                self._stdio_context = None
        except Exception as e:
            logger.error(f"Error closing stdio: {e}")

    async def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Any:
        """
        Call an MCP tool

        Args:
            tool_name: Name of the tool to call
            arguments: Tool arguments

        Returns:
            Tool result
        """
        if not self.session:
            logger.error("❌ DEBUG: Not connected to MCP server")
            raise RuntimeError("Not connected to MCP server")

        try:
            logger.info(f"🔧 DEBUG: MCP call_tool starting: {tool_name}")
            logger.info(f"📊 DEBUG: MCP arguments: {arguments}")

            result = await self.session.call_tool(tool_name, arguments)
            
            logger.info(f"✅ DEBUG: MCP call_tool completed, processing result...")
            logger.info(f"📋 DEBUG: Raw result type: {type(result)}")
            logger.info(f"📄 DEBUG: Raw result: {result}")

            # Extract text content from result
            if result.content:
                logger.info(f"🔍 DEBUG: Result has {len(result.content)} content items")
                # MCP returns list of TextContent
                text_result = ""
                for i, content in enumerate(result.content):
                    logger.info(f"📝 DEBUG: Content {i}: type={type(content)}, hasattr_text={hasattr(content, 'text')}")
                    if hasattr(content, 'text'):
                        text_result += content.text
                        logger.info(f"📄 DEBUG: Added text content (length: {len(content.text)})")

                logger.info(f"📋 DEBUG: Combined text result length: {len(text_result)}")
                logger.info(f"📄 DEBUG: Text result preview: {text_result[:300]}...")

                # Try to parse as JSON
                try:
                    parsed_result = json.loads(text_result)
                    logger.info(f"✅ DEBUG: Successfully parsed as JSON")
                    return parsed_result
                except json.JSONDecodeError as json_err:
                    logger.warning(f"⚠️ DEBUG: JSON decode failed: {json_err}, returning raw text")
                    return text_result

            logger.warning("⚠️ DEBUG: Result has no content, returning None")
            return None

        except Exception as e:
            logger.error(f"❌ DEBUG: Error calling tool {tool_name}: {e}")
            logger.error(f"❌ DEBUG: Exception type: {type(e)}")
            import traceback
            logger.error(f"❌ DEBUG: Traceback: {traceback.format_exc()}")
            raise

    def get_available_tools(self) -> List[Dict[str, Any]]:
        """Get list of available tools"""
        return self.tools

    def get_tool_schema(self, tool_name: str) -> Optional[Dict[str, Any]]:
        """Get schema for a specific tool"""
        for tool in self.tools:
            if tool["name"] == tool_name:
                return tool
        return None


@asynccontextmanager
async def get_mcp_client():
    """Context manager for MCP client"""
    client = MCPClient()
    try:
        await client.connect()
        yield client
    finally:
        await client.disconnect()
