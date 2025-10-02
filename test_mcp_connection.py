#!/usr/bin/env python3
"""
Simple test to verify MCP client-server connection
"""

import asyncio
import sys
import logging
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


async def test_connection():
    """Test MCP connection"""
    logger.info("Starting connection test...")

    # Server parameters
    server_script = Path(__file__).parent / "mcp_server" / "run_server.py"
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_script)],
        env=None
    )

    logger.info(f"Server command: {sys.executable} {server_script}")

    try:
        # Connect using context manager (proper way)
        async with stdio_client(server_params) as (read_stream, write_stream):
            logger.info("Streams created successfully")

            # Create session
            async with ClientSession(read_stream, write_stream) as session:
                logger.info("Session created, initializing...")

                # Initialize
                init_result = await session.initialize()
                logger.info(f"Initialized! Result: {init_result}")

                # List tools
                tools_result = await session.list_tools()
                logger.info(f"Found {len(tools_result.tools)} tools:")
                for tool in tools_result.tools:
                    logger.info(f"  - {tool.name}: {tool.description[:60]}...")

                logger.info("Connection test successful!")

    except Exception as e:
        logger.error(f"Connection test failed: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    asyncio.run(test_connection())
