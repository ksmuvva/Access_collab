#!/usr/bin/env python3
"""
Quick test to verify the original issue is fixed
"""

import sys
import os

# Add agent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'agent'))

from agent.cli_agent import AccessibilityAgent

def test_original_issue():
    """Test the original problematic input"""
    agent = AccessibilityAgent()
    
    original_input = "check accessibliy for google.com"
    
    print("🔍 Testing Original Issue")
    print("=" * 50)
    print(f"Input: '{original_input}'")
    print()
    
    interpretation = agent._interpret_prompt(original_input)
    
    print("Results:")
    print(f"  Tool: {interpretation['tool']}")
    print(f"  URL: {interpretation['arguments'].get('url', 'NOT FOUND')}")
    print(f"  Level: {interpretation['arguments'].get('level', 'N/A')}")
    
    if interpretation['arguments'].get('url'):
        print("\n✅ SUCCESS: URL properly detected and normalized!")
        print(f"   Original: google.com")
        print(f"   Normalized: {interpretation['arguments']['url']}")
        print(f"   Tool selected: {interpretation['tool']}")
    else:
        print("\n❌ FAILED: URL not detected")
    
    print("\n" + "=" * 50)
    print("The agent should now work correctly with the command:")
    print("'check accessibliy for google.com'")

if __name__ == "__main__":
    test_original_issue()