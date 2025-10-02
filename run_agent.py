#!/usr/bin/env python3
"""
Standalone runner for Accessibility CLI Agent
"""

import sys
import os

# Add agent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'agent'))

from agent.cli import main

if __name__ == "__main__":
    sys.exit(main())
