"""
Accessibility MCP Server
Provides tools for WCAG 2.2 accessibility checking
"""

import asyncio
import logging
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from .tools.text_alternatives import scan_text_alternatives
from .tools.keyboard_accessible import scan_keyboard_accessible
from .tools.distinguishable import scan_distinguishable
from .tools.navigable import scan_navigable
from .tools.report_generator import generate_accessibility_report
from .tools.wave_scanner import scan_with_wave
from .tools.lighthouse_scanner import scan_with_lighthouse
from .tools.pa11y_scanner import scan_with_pa11y
from .tools.accessibility_insights import scan_with_accessibility_insights

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize MCP Server
app = Server("accessibility-mcp-server")

# Define available tools
TOOLS = [
    Tool(
        name="scan_text_alternatives",
        description="""Scans for WCAG 2.2 Level A/AA text alternatives violations.
        Checks: Alt text for images, ARIA labels, form labels, button text.
        WCAG Guidelines: 1.1.1 Non-text Content""",
        inputSchema={
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL of the webpage to scan"
                },
                "html_content": {
                    "type": "string",
                    "description": "Optional: Raw HTML content to scan instead of URL"
                },
                "level": {
                    "type": "string",
                    "enum": ["A", "AA", "AAA"],
                    "default": "AA",
                    "description": "WCAG conformance level"
                }
            },
            "oneOf": [
                {"required": ["url"]},
                {"required": ["html_content"]}
            ]
        }
    ),
    Tool(
        name="scan_keyboard_accessible",
        description="""Scans for keyboard accessibility issues.
        Checks: Focus indicators, tab order, keyboard traps, skip links.
        WCAG Guidelines: 2.1.1 Keyboard, 2.1.2 No Keyboard Trap, 2.4.7 Focus Visible""",
        inputSchema={
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL of the webpage to scan"
                },
                "html_content": {
                    "type": "string",
                    "description": "Optional: Raw HTML content to scan"
                },
                "level": {
                    "type": "string",
                    "enum": ["A", "AA", "AAA"],
                    "default": "AA"
                }
            },
            "oneOf": [
                {"required": ["url"]},
                {"required": ["html_content"]}
            ]
        }
    ),
    Tool(
        name="scan_distinguishable",
        description="""Scans for visual distinguishability issues.
        Checks: Color contrast, text sizing, use of color alone.
        WCAG Guidelines: 1.4.3 Contrast (Minimum), 1.4.4 Resize Text, 1.4.1 Use of Color""",
        inputSchema={
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL of the webpage to scan"
                },
                "html_content": {
                    "type": "string",
                    "description": "Optional: Raw HTML content to scan"
                },
                "level": {
                    "type": "string",
                    "enum": ["A", "AA", "AAA"],
                    "default": "AA"
                }
            },
            "oneOf": [
                {"required": ["url"]},
                {"required": ["html_content"]}
            ]
        }
    ),
    Tool(
        name="scan_navigable",
        description="""Scans for navigation and structure issues.
        Checks: Heading hierarchy, link text, page titles, landmarks.
        WCAG Guidelines: 2.4.1 Bypass Blocks, 2.4.2 Page Titled, 2.4.4 Link Purpose, 2.4.6 Headings and Labels""",
        inputSchema={
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL of the webpage to scan"
                },
                "html_content": {
                    "type": "string",
                    "description": "Optional: Raw HTML content to scan"
                },
                "level": {
                    "type": "string",
                    "enum": ["A", "AA", "AAA"],
                    "default": "AA"
                }
            },
            "oneOf": [
                {"required": ["url"]},
                {"required": ["html_content"]}
            ]
        }
    ),
    Tool(
        name="generate_accessibility_report",
        description="""Generates a comprehensive accessibility report.
        Aggregates results from multiple scans and provides WCAG 2.2 compliance summary.""",
        inputSchema={
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL of the webpage to scan"
                },
                "scan_types": {
                    "type": "array",
                    "items": {
                        "type": "string",
                        "enum": ["text_alternatives", "keyboard", "distinguishable", "navigable", "all"]
                    },
                    "default": ["all"],
                    "description": "Types of scans to include in report"
                },
                "level": {
                    "type": "string",
                    "enum": ["A", "AA", "AAA"],
                    "default": "AA"
                },
                "format": {
                    "type": "string",
                    "enum": ["json", "markdown", "html"],
                    "default": "json"
                }
            },
            "required": ["url"]
        }
    ),
    Tool(
        name="scan_with_wave",
        description="""Scan with WAVE (WebAIM) - Visual accessibility evaluation.
        Provides visual feedback, identifies errors/alerts/features, contrast analysis.
        WAVE API key required (free tier available at https://wave.webaim.org/api/).
        Best for: Learning accessibility, visual issue identification.""",
        inputSchema={
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL of the webpage to scan"
                },
                "level": {
                    "type": "string",
                    "enum": ["A", "AA", "AAA"],
                    "default": "AA"
                },
                "api_key": {
                    "type": "string",
                    "description": "WAVE API key (optional, uses demo mode without key)"
                }
            },
            "required": ["url"]
        }
    ),
    Tool(
        name="scan_with_lighthouse",
        description="""Scan with Google Lighthouse - Comprehensive web quality audit.
        Provides accessibility score (0-100), performance metrics, SEO analysis.
        Requires: Node.js and Lighthouse CLI (npm install -g lighthouse).
        Best for: Overall site quality, performance correlation.""",
        inputSchema={
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL of the webpage to scan"
                },
                "level": {
                    "type": "string",
                    "enum": ["A", "AA", "AAA"],
                    "default": "AA"
                },
                "categories": {
                    "type": "array",
                    "items": {
                        "type": "string",
                        "enum": ["accessibility", "performance", "seo", "best-practices", "pwa"]
                    },
                    "default": ["accessibility"],
                    "description": "Audit categories to include"
                }
            },
            "required": ["url"]
        }
    ),
    Tool(
        name="scan_with_pa11y",
        description="""Scan with Pa11y - Command-line accessibility testing.
        Uses HTML CodeSniffer, supports WCAG 2.0/2.1/2.2, threshold-based testing.
        Requires: Node.js and Pa11y CLI (npm install -g pa11y).
        Best for: CI/CD integration, automated testing pipelines.""",
        inputSchema={
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL of the webpage to scan"
                },
                "level": {
                    "type": "string",
                    "enum": ["A", "AA", "AAA"],
                    "default": "AA"
                }
            },
            "required": ["url"]
        }
    ),
    Tool(
        name="scan_with_accessibility_insights",
        description="""Scan with Microsoft Accessibility Insights - Enterprise-grade testing.
        Three modes: automated, assisted, manual. Powered by axe-core.
        Provides Section 508 compliance, guided manual testing, comprehensive reporting.
        Best for: Enterprise compliance, comprehensive audits.""",
        inputSchema={
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL of the webpage to scan"
                },
                "html_content": {
                    "type": "string",
                    "description": "Optional: Raw HTML content to scan"
                },
                "level": {
                    "type": "string",
                    "enum": ["A", "AA", "AAA"],
                    "default": "AA"
                },
                "scan_type": {
                    "type": "string",
                    "enum": ["automated", "assisted", "manual"],
                    "default": "automated",
                    "description": "Type of scan to perform"
                }
            },
            "oneOf": [
                {"required": ["url"]},
                {"required": ["html_content"]}
            ]
        }
    )
]


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available accessibility checking tools"""
    return TOOLS


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool execution"""
    try:
        logger.info(f"Executing tool: {name} with arguments: {arguments}")

        if name == "scan_text_alternatives":
            result = await scan_text_alternatives(
                url=arguments.get("url"),
                html_content=arguments.get("html_content"),
                level=arguments.get("level", "AA")
            )
        elif name == "scan_keyboard_accessible":
            result = await scan_keyboard_accessible(
                url=arguments.get("url"),
                html_content=arguments.get("html_content"),
                level=arguments.get("level", "AA")
            )
        elif name == "scan_distinguishable":
            result = await scan_distinguishable(
                url=arguments.get("url"),
                html_content=arguments.get("html_content"),
                level=arguments.get("level", "AA")
            )
        elif name == "scan_navigable":
            result = await scan_navigable(
                url=arguments.get("url"),
                html_content=arguments.get("html_content"),
                level=arguments.get("level", "AA")
            )
        elif name == "generate_accessibility_report":
            result = await generate_accessibility_report(
                url=arguments["url"],
                scan_types=arguments.get("scan_types", ["all"]),
                level=arguments.get("level", "AA"),
                format=arguments.get("format", "json")
            )
        elif name == "scan_with_wave":
            result = await scan_with_wave(
                url=arguments.get("url"),
                level=arguments.get("level", "AA"),
                api_key=arguments.get("api_key")
            )
        elif name == "scan_with_lighthouse":
            result = await scan_with_lighthouse(
                url=arguments.get("url"),
                level=arguments.get("level", "AA"),
                categories=arguments.get("categories", ["accessibility"])
            )
        elif name == "scan_with_pa11y":
            result = await scan_with_pa11y(
                url=arguments.get("url"),
                level=arguments.get("level", "AA")
            )
        elif name == "scan_with_accessibility_insights":
            result = await scan_with_accessibility_insights(
                url=arguments.get("url"),
                html_content=arguments.get("html_content"),
                level=arguments.get("level", "AA"),
                scan_type=arguments.get("scan_type", "automated")
            )
        else:
            raise ValueError(f"Unknown tool: {name}")

        return [TextContent(type="text", text=str(result))]

    except Exception as e:
        logger.error(f"Error executing tool {name}: {str(e)}")
        return [TextContent(
            type="text",
            text=f"Error executing {name}: {str(e)}"
        )]


async def main():
    """Start the MCP server"""
    logger.info("Starting Accessibility MCP Server...")
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
