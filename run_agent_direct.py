#!/usr/bin/env python3
"""
Direct runner - runs agent in same process with proper I/O
"""

import sys
import os
import asyncio

# Add agent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'agent'))

from agent.cli import run_cli

if __name__ == "__main__":
    sys.exit(asyncio.run(run_cli()))