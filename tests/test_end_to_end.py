"""
End-to-End Test Scenarios
Tests complete workflows from user prompt to final output
"""

import asyncio
import sys
import os
from pathlib import Path

# Add paths
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'agent'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'mcp_server'))

from agent.cli_agent import AccessibilityAgent


class TestScenarios:
    """End-to-end test scenarios"""

    def __init__(self):
        self.agent = None
        self.test_results = []

    async def setup(self):
        """Setup test environment"""
        print("\n🔧 Setting up test environment...")
        self.agent = AccessibilityAgent()
        await self.agent.initialize()
        print("✅ Test environment ready\n")

    async def teardown(self):
        """Cleanup test environment"""
        if self.agent:
            await self.agent.shutdown()

    def record_result(self, test_name: str, passed: bool, details: str = ""):
        """Record test result"""
        self.test_results.append({
            "test": test_name,
            "passed": passed,
            "details": details
        })

    async def test_scenario_1_simple_url_check(self):
        """
        Scenario 1: Simple URL Accessibility Check
        User wants to check overall accessibility of a website
        """
        print("="*70)
        print("TEST SCENARIO 1: Simple URL Accessibility Check")
        print("="*70)
        print("\nUser Story:")
        print("As a developer, I want to check the accessibility of my website")
        print("So that I can ensure it meets WCAG standards\n")

        try:
            # Simulate user prompt
            prompt = "Check accessibility for https://example.com"
            print(f"User Prompt: '{prompt}'")

            # Agent should interpret this as a comprehensive report request
            interpretation = self.agent._interpret_prompt(prompt)

            print(f"\nAgent Interpretation:")
            print(f"  Tool: {interpretation['tool']}")
            print(f"  URL: {interpretation['arguments'].get('url', 'Not found')}")
            print(f"  Level: {interpretation['arguments'].get('level', 'Not found')}")

            # Verify correct interpretation
            assert interpretation['tool'] == 'generate_accessibility_report', \
                f"Expected 'generate_accessibility_report', got {interpretation['tool']}"
            assert interpretation['arguments'].get('url') == 'https://example.com', \
                "URL not extracted correctly"
            assert interpretation['arguments'].get('level') == 'AA', \
                "Default level should be AA"

            print("\n✅ Scenario 1: PASSED")
            self.record_result("Scenario 1", True, "URL check interpreted correctly")
            return True

        except Exception as e:
            print(f"\n❌ Scenario 1: FAILED - {e}")
            self.record_result("Scenario 1", False, str(e))
            return False

    async def test_scenario_2_specific_check(self):
        """
        Scenario 2: Specific Accessibility Check
        User wants to check only keyboard accessibility
        """
        print("\n" + "="*70)
        print("TEST SCENARIO 2: Specific Accessibility Check (Keyboard)")
        print("="*70)
        print("\nUser Story:")
        print("As a QA tester, I want to check keyboard navigation")
        print("So that I can verify users can navigate without a mouse\n")

        try:
            prompt = "Scan https://mysite.com for keyboard navigation issues"
            print(f"User Prompt: '{prompt}'")

            interpretation = self.agent._interpret_prompt(prompt)

            print(f"\nAgent Interpretation:")
            print(f"  Tool: {interpretation['tool']}")
            print(f"  URL: {interpretation['arguments'].get('url')}")

            assert interpretation['tool'] == 'scan_keyboard_accessible', \
                f"Expected 'scan_keyboard_accessible', got {interpretation['tool']}"
            assert 'mysite.com' in interpretation['arguments'].get('url', ''), \
                "URL not extracted correctly"

            print("\n✅ Scenario 2: PASSED")
            self.record_result("Scenario 2", True, "Keyboard check routed correctly")
            return True

        except Exception as e:
            print(f"\n❌ Scenario 2: FAILED - {e}")
            self.record_result("Scenario 2", False, str(e))
            return False

    async def test_scenario_3_color_contrast_check(self):
        """
        Scenario 3: Color Contrast Specific Check
        User wants to verify color contrast for accessibility
        """
        print("\n" + "="*70)
        print("TEST SCENARIO 3: Color Contrast Check")
        print("="*70)
        print("\nUser Story:")
        print("As a designer, I want to check color contrast")
        print("So that I can ensure text is readable for all users\n")

        try:
            prompt = "Check color contrast on https://example.com"
            print(f"User Prompt: '{prompt}'")

            interpretation = self.agent._interpret_prompt(prompt)

            print(f"\nAgent Interpretation:")
            print(f"  Tool: {interpretation['tool']}")
            print(f"  URL: {interpretation['arguments'].get('url')}")

            assert interpretation['tool'] == 'scan_distinguishable', \
                f"Expected 'scan_distinguishable', got {interpretation['tool']}"

            print("\n✅ Scenario 3: PASSED")
            self.record_result("Scenario 3", True, "Contrast check routed correctly")
            return True

        except Exception as e:
            print(f"\n❌ Scenario 3: FAILED - {e}")
            self.record_result("Scenario 3", False, str(e))
            return False

    async def test_scenario_4_wcag_level_specification(self):
        """
        Scenario 4: WCAG Level Specification
        User wants to check for AAA compliance
        """
        print("\n" + "="*70)
        print("TEST SCENARIO 4: WCAG Level Specification")
        print("="*70)
        print("\nUser Story:")
        print("As a compliance officer, I want to check WCAG AAA compliance")
        print("So that I can meet enhanced accessibility standards\n")

        try:
            prompt = "Check WCAG AAA compliance for https://example.com"
            print(f"User Prompt: '{prompt}'")

            interpretation = self.agent._interpret_prompt(prompt)

            print(f"\nAgent Interpretation:")
            print(f"  Tool: {interpretation['tool']}")
            print(f"  Level: {interpretation['arguments'].get('level')}")

            assert interpretation['arguments'].get('level') == 'AAA', \
                f"Expected level 'AAA', got {interpretation['arguments'].get('level')}"

            print("\n✅ Scenario 4: PASSED")
            self.record_result("Scenario 4", True, "WCAG level parsed correctly")
            return True

        except Exception as e:
            print(f"\n❌ Scenario 4: FAILED - {e}")
            self.record_result("Scenario 4", False, str(e))
            return False

    async def test_scenario_5_report_format(self):
        """
        Scenario 5: Report Format Request
        User wants markdown report
        """
        print("\n" + "="*70)
        print("TEST SCENARIO 5: Report Format Specification")
        print("="*70)
        print("\nUser Story:")
        print("As a project manager, I want a markdown report")
        print("So that I can include it in our documentation\n")

        try:
            prompt = "Generate markdown report for https://example.com"
            print(f"User Prompt: '{prompt}'")

            interpretation = self.agent._interpret_prompt(prompt)

            print(f"\nAgent Interpretation:")
            print(f"  Tool: {interpretation['tool']}")
            print(f"  Format: {interpretation['arguments'].get('format')}")

            assert interpretation['tool'] == 'generate_accessibility_report', \
                "Should route to report generator"
            assert interpretation['arguments'].get('format') == 'markdown', \
                f"Expected format 'markdown', got {interpretation['arguments'].get('format')}"

            print("\n✅ Scenario 5: PASSED")
            self.record_result("Scenario 5", True, "Format specification parsed")
            return True

        except Exception as e:
            print(f"\n❌ Scenario 5: FAILED - {e}")
            self.record_result("Scenario 5", False, str(e))
            return False

    async def test_scenario_6_alt_text_check(self):
        """
        Scenario 6: Alt Text Specific Check
        User wants to verify images have alt text
        """
        print("\n" + "="*70)
        print("TEST SCENARIO 6: Alt Text Verification")
        print("="*70)
        print("\nUser Story:")
        print("As a content editor, I want to check if images have alt text")
        print("So that I can fix any missing descriptions\n")

        try:
            prompt = "Test alt text for https://example.com"
            print(f"User Prompt: '{prompt}'")

            interpretation = self.agent._interpret_prompt(prompt)

            print(f"\nAgent Interpretation:")
            print(f"  Tool: {interpretation['tool']}")

            assert interpretation['tool'] == 'scan_text_alternatives', \
                f"Expected 'scan_text_alternatives', got {interpretation['tool']}"

            print("\n✅ Scenario 6: PASSED")
            self.record_result("Scenario 6", True, "Alt text check routed correctly")
            return True

        except Exception as e:
            print(f"\n❌ Scenario 6: FAILED - {e}")
            self.record_result("Scenario 6", False, str(e))
            return False

    async def test_scenario_7_missing_url(self):
        """
        Scenario 7: Error Handling - Missing URL
        User forgets to provide URL
        """
        print("\n" + "="*70)
        print("TEST SCENARIO 7: Error Handling - Missing URL")
        print("="*70)
        print("\nUser Story:")
        print("As a user, when I forget to provide a URL")
        print("I should receive a helpful error message\n")

        try:
            prompt = "Check accessibility"
            print(f"User Prompt: '{prompt}'")

            response = await self.agent.process_prompt(prompt)

            print(f"\nAgent Response:")
            print(response[:200] + "..." if len(response) > 200 else response)

            # Should contain helpful message about providing URL
            assert "URL" in response or "url" in response, \
                "Error message should mention URL"

            print("\n✅ Scenario 7: PASSED")
            self.record_result("Scenario 7", True, "Error handled gracefully")
            return True

        except Exception as e:
            print(f"\n❌ Scenario 7: FAILED - {e}")
            self.record_result("Scenario 7", False, str(e))
            return False

    async def test_scenario_8_help_command(self):
        """
        Scenario 8: Help Command
        User needs help using the agent
        """
        print("\n" + "="*70)
        print("TEST SCENARIO 8: Help Command")
        print("="*70)
        print("\nUser Story:")
        print("As a new user, I want to see help information")
        print("So that I can learn how to use the agent\n")

        try:
            help_text = self.agent.get_help()

            print("Agent Help Text:")
            print(help_text[:300] + "..." if len(help_text) > 300 else help_text)

            assert "USAGE" in help_text or "usage" in help_text.lower(), \
                "Help should contain usage information"
            assert "example" in help_text.lower(), \
                "Help should contain examples"

            print("\n✅ Scenario 8: PASSED")
            self.record_result("Scenario 8", True, "Help command works")
            return True

        except Exception as e:
            print(f"\n❌ Scenario 8: FAILED - {e}")
            self.record_result("Scenario 8", False, str(e))
            return False

    async def test_scenario_9_tools_listing(self):
        """
        Scenario 9: List Available Tools
        User wants to see what tools are available
        """
        print("\n" + "="*70)
        print("TEST SCENARIO 9: List Available Tools")
        print("="*70)
        print("\nUser Story:")
        print("As a user, I want to see available tools")
        print("So that I know what checks I can perform\n")

        try:
            tools_text = self.agent.list_tools()

            print("Available Tools:")
            print(tools_text[:400] + "..." if len(tools_text) > 400 else tools_text)

            # Should list all 5 tools
            assert "scan_text_alternatives" in tools_text, "Should list text alternatives"
            assert "scan_keyboard_accessible" in tools_text, "Should list keyboard"
            assert "scan_distinguishable" in tools_text, "Should list distinguishable"
            assert "scan_navigable" in tools_text, "Should list navigable"
            assert "generate_accessibility_report" in tools_text, "Should list report generator"

            print("\n✅ Scenario 9: PASSED")
            self.record_result("Scenario 9", True, "All tools listed")
            return True

        except Exception as e:
            print(f"\n❌ Scenario 9: FAILED - {e}")
            self.record_result("Scenario 9", False, str(e))
            return False

    async def test_scenario_10_html_content_scan(self):
        """
        Scenario 10: HTML Content Scanning
        Test with actual HTML content
        """
        print("\n" + "="*70)
        print("TEST SCENARIO 10: HTML Content Scanning")
        print("="*70)
        print("\nUser Story:")
        print("As a developer, I want to test HTML snippets")
        print("So that I can verify fixes before deployment\n")

        try:
            # Load sample HTML
            sample_html_path = Path(__file__).parent.parent / "examples" / "sample.html"

            if sample_html_path.exists():
                with open(sample_html_path, 'r') as f:
                    html_content = f.read()

                print(f"Testing with sample HTML ({len(html_content)} chars)")

                # Test with text alternatives tool
                result = await self.agent.mcp_client.call_tool(
                    "scan_text_alternatives",
                    {
                        "html_content": html_content,
                        "level": "AA"
                    }
                )

                print(f"\nScan Result:")
                if isinstance(result, dict) and 'summary' in result:
                    print(f"  Violations: {result['summary'].get('total_violations', 0)}")
                    print(f"  Issues: {result['summary'].get('total_issues', 0)}")

                    assert result['summary'].get('total_violations', 0) > 0, \
                        "Sample HTML should have violations"

                    print("\n✅ Scenario 10: PASSED")
                    self.record_result("Scenario 10", True, "HTML content scan works")
                    return True
                else:
                    print("⚠️  Scenario 10: SKIPPED - Invalid result format")
                    self.record_result("Scenario 10", False, "Invalid result")
                    return False
            else:
                print("⚠️  Scenario 10: SKIPPED - Sample HTML not found")
                self.record_result("Scenario 10", False, "Sample file missing")
                return False

        except Exception as e:
            print(f"\n❌ Scenario 10: FAILED - {e}")
            self.record_result("Scenario 10", False, str(e))
            return False

    def print_summary(self):
        """Print test summary"""
        print("\n" + "="*70)
        print("END-TO-END TEST SUMMARY")
        print("="*70)

        passed = sum(1 for r in self.test_results if r['passed'])
        total = len(self.test_results)

        print(f"\n📊 Results: {passed}/{total} tests passed\n")

        for result in self.test_results:
            status = "✅ PASS" if result['passed'] else "❌ FAIL"
            print(f"{status:8} | {result['test']}")
            if result['details'] and not result['passed']:
                print(f"         └─ {result['details']}")

        print(f"\n{'='*70}")

        if passed == total:
            print("🎉 All end-to-end tests passed!")
            return 0
        else:
            print(f"⚠️  {total - passed} test(s) failed")
            return 1


async def run_all_scenarios():
    """Run all test scenarios"""
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " "*18 + "END-TO-END TEST SCENARIOS" + " "*25 + "║")
    print("╚" + "="*68 + "╝")

    scenarios = TestScenarios()

    try:
        await scenarios.setup()

        # Run all scenarios
        await scenarios.test_scenario_1_simple_url_check()
        await scenarios.test_scenario_2_specific_check()
        await scenarios.test_scenario_3_color_contrast_check()
        await scenarios.test_scenario_4_wcag_level_specification()
        await scenarios.test_scenario_5_report_format()
        await scenarios.test_scenario_6_alt_text_check()
        await scenarios.test_scenario_7_missing_url()
        await scenarios.test_scenario_8_help_command()
        await scenarios.test_scenario_9_tools_listing()
        await scenarios.test_scenario_10_html_content_scan()

        # Print summary
        scenarios.print_summary()

        return 0 if all(r['passed'] for r in scenarios.test_results) else 1

    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        return 1

    finally:
        await scenarios.teardown()


if __name__ == "__main__":
    print("\n⚠️  Prerequisites:")
    print("  1. All dependencies installed")
    print("  2. ANTHROPIC_API_KEY set in .env")
    print("  3. ChromeDriver available")
    print("  4. MCP server accessible\n")

    try:
        exit_code = asyncio.run(run_all_scenarios())
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nTests interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nFatal error: {e}")
        sys.exit(1)
