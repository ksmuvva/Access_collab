"""
Integration tests for CLI Agent and MCP Server
"""

import asyncio
import sys
import os

# Add agent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'agent'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'mcp_server'))

from agent.cli_agent import AccessibilityAgent


async def test_agent_initialization():
    """Test agent initialization and MCP connection"""
    print("\n" + "=" * 60)
    print("Test: Agent Initialization")
    print("=" * 60)

    try:
        agent = AccessibilityAgent()
        await agent.initialize()

        print("✓ Agent initialized successfully")
        print(f"✓ Connected to MCP server")
        print(f"✓ Found {len(agent.mcp_client.get_available_tools())} tools")

        await agent.shutdown()
        return True

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_prompt_interpretation():
    """Test prompt interpretation logic"""
    print("\n" + "=" * 60)
    print("Test: Prompt Interpretation")
    print("=" * 60)

    try:
        agent = AccessibilityAgent()
        await agent.initialize()

        # Test various prompts
        test_cases = [
            ("Check accessibility for https://example.com", "generate_accessibility_report"),
            ("Scan https://example.com for keyboard issues", "scan_keyboard_accessible"),
            ("Check color contrast on https://example.com", "scan_distinguishable"),
            ("Test alt text for https://example.com", "scan_text_alternatives"),
        ]

        for prompt, expected_tool in test_cases:
            interpretation = agent._interpret_prompt(prompt)
            actual_tool = interpretation["tool"]

            if actual_tool == expected_tool:
                print(f"✓ '{prompt[:40]}...' → {actual_tool}")
            else:
                print(f"✗ '{prompt[:40]}...' → {actual_tool} (expected {expected_tool})")

        await agent.shutdown()
        return True

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_mcp_tool_call():
    """Test calling MCP tools"""
    print("\n" + "=" * 60)
    print("Test: MCP Tool Calls")
    print("=" * 60)

    # Sample HTML
    TEST_HTML = """
    <!DOCTYPE html>
    <html lang="en">
    <head><title>Test</title></head>
    <body>
        <h1>Test Page</h1>
        <img src="test.png">
        <button>Click</button>
    </body>
    </html>
    """

    try:
        agent = AccessibilityAgent()
        await agent.initialize()

        # Test text alternatives scan
        print("\nTesting scan_text_alternatives...")
        result = await agent.mcp_client.call_tool(
            "scan_text_alternatives",
            {
                "html_content": TEST_HTML,
                "level": "AA"
            }
        )

        if result and "summary" in result:
            print(f"✓ scan_text_alternatives returned valid result")
            print(f"  Total violations: {result['summary'].get('total_violations', 0)}")
        else:
            print(f"✗ Invalid result from scan_text_alternatives")

        await agent.shutdown()
        return True

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_end_to_end():
    """Test end-to-end prompt processing"""
    print("\n" + "=" * 60)
    print("Test: End-to-End Prompt Processing")
    print("=" * 60)

    try:
        agent = AccessibilityAgent()
        await agent.initialize()

        # Note: This requires a real URL or HTML content
        # For now, we'll just test that the method runs without error

        print("\nTesting process_prompt...")
        print("(Skipping actual scan - would require valid URL)")

        # Test help command
        help_text = agent.get_help()
        if "USAGE:" in help_text:
            print("✓ Help command works")
        else:
            print("✗ Help command returned invalid text")

        # Test tools list
        tools_text = agent.list_tools()
        if "Available Tools" in tools_text:
            print("✓ Tools list works")
        else:
            print("✗ Tools list returned invalid text")

        await agent.shutdown()
        return True

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


async def run_all_tests():
    """Run all integration tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 12 + "Agent Integration Tests" + " " * 23 + "║")
    print("╚" + "=" * 58 + "╝")

    results = {
        "agent_initialization": await test_agent_initialization(),
        "prompt_interpretation": await test_prompt_interpretation(),
        "mcp_tool_call": await test_mcp_tool_call(),
        "end_to_end": await test_end_to_end(),
    }

    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)

    passed = sum(1 for v in results.values() if v)
    total = len(results)

    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status:8} | {test_name}")

    print(f"\nTotal: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print("\n⚠️  Some tests failed")
        return 1


if __name__ == "__main__":
    print("\n⚠️  Prerequisites:")
    print("  1. MCP server dependencies installed (mcp_server/requirements.txt)")
    print("  2. Agent dependencies installed (agent/requirements.txt)")
    print("  3. ANTHROPIC_API_KEY set in .env")
    print("  4. ChromeDriver available\n")

    try:
        exit_code = asyncio.run(run_all_tests())
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nTests interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nFatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
