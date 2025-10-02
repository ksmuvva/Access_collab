#!/usr/bin/env python3
"""
Test script for URL extraction and prompt interpretation
"""

import sys
import os
import re

# Add agent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'agent'))

from agent.cli_agent import AccessibilityAgent

def test_url_extraction():
    """Test URL extraction functionality"""
    agent = AccessibilityAgent()
    
    test_cases = [
        "check accessibliy for google.com",
        "scan https://example.com for issues",
        "test facebook.com",
        "analyze github.io accessibility",
        "check localhost:3000",
        "scan 192.168.1.1:8080",
        "test www.microsoft.com",
        "check accessibility for amazon.co.uk"
    ]
    
    print("🧪 Testing URL Extraction and Prompt Interpretation")
    print("=" * 60)
    
    for i, test_prompt in enumerate(test_cases, 1):
        print(f"\n{i}. Input: '{test_prompt}'")
        
        interpretation = agent._interpret_prompt(test_prompt)
        
        print(f"   Tool: {interpretation['tool']}")
        print(f"   URL: {interpretation['arguments'].get('url', 'NOT FOUND')}")
        print(f"   Level: {interpretation['arguments'].get('level', 'N/A')}")
        
        if interpretation['arguments'].get('url'):
            print(f"   ✅ SUCCESS")
        else:
            print(f"   ❌ FAILED - No URL detected")

def test_pattern_matching():
    """Test regex patterns"""
    print("\n🔍 Testing Regex Patterns")
    print("=" * 40)
    
    test_urls = [
        "google.com",
        "https://example.com",
        "www.github.io",
        "localhost:3000",
        "192.168.1.1:8080",
        "sub.domain.co.uk",
        "test-site.org"
    ]
    
    # Domain patterns
    domain_patterns = [
        r'\b([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b',  # Standard domains
        r'\b[a-zA-Z0-9-]+\.(com|org|net|edu|gov|co\.uk|io|app)\b',  # Common TLDs
        r'\blocalhost(:[0-9]+)?\b',  # Localhost
        r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}(:[0-9]+)?\b'  # IP addresses
    ]
    
    for url in test_urls:
        print(f"\nTesting: '{url}'")
        
        # Test full URL pattern
        full_match = re.search(r'https?://[^\s]+', url)
        print(f"  Full URL: {'✅' if full_match else '❌'}")
        
        # Test domain patterns
        found = False
        for pattern in domain_patterns:
            domain_match = re.search(pattern, url, re.IGNORECASE)
            if domain_match:
                print(f"  Domain: ✅ (pattern: {pattern[:20]}...)")
                found = True
                break
        
        if not found:
            print(f"  Domain: ❌")

if __name__ == "__main__":
    test_pattern_matching()
    test_url_extraction()
    
    print("\n" + "=" * 60)
    print("✅ Testing complete!")
    print("\nThe agent should now handle:")
    print("- URLs without protocol (google.com → https://google.com)")
    print("- Common typos (accessibliy → accessibility)")
    print("- Better error messages")
    print("- Improved pattern matching")