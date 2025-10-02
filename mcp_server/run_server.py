#!/usr/bin/env python3
"""
Quick start script for Accessibility MCP Server
"""

import sys
import asyncio
import logging
from pathlib import Path

# Add parent directory to path to make mcp_server a package
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from mcp_server.server import main

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    print("=" * 60)
    print("Accessibility MCP Server")
    print("WCAG 2.2 Compliance Checker")
    print("=" * 60)
    print("\nStarting server...")
    print("Available tools:")
    print("  - scan_text_alternatives")
    print("  - scan_keyboard_accessible")
    print("  - scan_distinguishable")
    print("  - scan_navigable")
    print("  - generate_accessibility_report")
    print("\nServer ready for connections via stdio transport")
    print("=" * 60)
    print()

    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\nServer stopped by user")
    except Exception as e:
        print(f"\n\nError: {e}")
        sys.exit(1)
