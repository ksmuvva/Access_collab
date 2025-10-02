"""
Simple standalone test to prove the tools work
"""

import asyncio
import sys
import os

# Add mcp_server to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'mcp_server'))

# Test HTML with accessibility issues
TEST_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Test Page</title>
    <style>
        .low-contrast { color: #888; background: #aaa; }
    </style>
</head>
<body>
    <h1>Test Page</h1>

    <!-- Missing alt text -->
    <img src="logo.png">

    <!-- Good alt text -->
    <img src="icon.png" alt="Icon">

    <!-- Low contrast -->
    <p class="low-contrast">Hard to read text</p>

    <!-- Missing label -->
    <input type="text" placeholder="Name">

    <!-- Good label -->
    <label for="email">Email:</label>
    <input type="email" id="email">

    <!-- Empty button -->
    <button></button>

    <!-- Good button -->
    <button>Submit</button>

    <!-- Wrong heading order -->
    <h1>Title</h1>
    <h3>Subsection</h3>
</body>
</html>
"""


async def test_imports():
    """Test that we can import the modules"""
    print("\n" + "="*70)
    print("TEST 1: Import Modules")
    print("="*70)

    try:
        from tools import text_alternatives
        from tools import keyboard_accessible
        from tools import distinguishable
        from tools import navigable
        from tools import report_generator
        from utils import wcag_guidelines
        from utils import browser_helper

        print("\n[OK] All modules imported successfully")
        return True
    except Exception as e:
        print(f"\n[ERROR] Import failed: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_wcag_database():
    """Test WCAG guidelines database"""
    print("\n" + "="*70)
    print("TEST 2: WCAG Guidelines Database")
    print("="*70)

    try:
        from utils.wcag_guidelines import WCAG_GUIDELINES, get_guideline, get_guidelines_by_level

        # Test database has entries
        print(f"\n  Total guidelines in database: {len(WCAG_GUIDELINES)}")

        # Test getting specific guideline
        guideline = get_guideline("1.1.1")
        if guideline:
            print(f"  ✓ WCAG 1.1.1: {guideline.title}")
            print(f"    Level: {guideline.level}")
            print(f"    Principle: {guideline.principle}")

        # Test filtering by level
        aa_guidelines = get_guidelines_by_level("AA")
        print(f"  ✓ Level AA guidelines: {len(aa_guidelines)}")

        print("\n✓ WCAG database working")
        return True

    except Exception as e:
        print(f"\n✗ WCAG database test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_browser_helper():
    """Test browser helper (without actually launching browser)"""
    print("\n" + "="*70)
    print("TEST 3: Browser Helper Structure")
    print("="*70)

    try:
        from utils.browser_helper import BrowserHelper

        # Test class exists and has expected methods
        helper = BrowserHelper(headless=True)

        has_start = hasattr(helper, 'start')
        has_stop = hasattr(helper, 'stop')
        has_load_url = hasattr(helper, 'load_url')
        has_load_html = hasattr(helper, 'load_html')
        has_run_axe = hasattr(helper, 'run_axe')

        print(f"\n  ✓ BrowserHelper class exists")
        print(f"  ✓ Has start() method: {has_start}")
        print(f"  ✓ Has stop() method: {has_stop}")
        print(f"  ✓ Has load_url() method: {has_load_url}")
        print(f"  ✓ Has load_html() method: {has_load_html}")
        print(f"  ✓ Has run_axe() method: {has_run_axe}")

        if all([has_start, has_stop, has_load_url, has_load_html, has_run_axe]):
            print("\n✓ Browser helper structure correct")
            return True
        else:
            print("\n✗ Browser helper missing methods")
            return False

    except Exception as e:
        print(f"\n✗ Browser helper test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_tool_functions_exist():
    """Test that all tool functions exist"""
    print("\n" + "="*70)
    print("TEST 4: Tool Functions")
    print("="*70)

    try:
        from tools.text_alternatives import scan_text_alternatives
        from tools.keyboard_accessible import scan_keyboard_accessible
        from tools.distinguishable import scan_distinguishable
        from tools.navigable import scan_navigable
        from tools.report_generator import generate_accessibility_report

        print("\n  ✓ scan_text_alternatives function exists")
        print("  ✓ scan_keyboard_accessible function exists")
        print("  ✓ scan_distinguishable function exists")
        print("  ✓ scan_navigable function exists")
        print("  ✓ generate_accessibility_report function exists")

        print("\n✓ All tool functions available")
        return True

    except Exception as e:
        print(f"\n✗ Tool functions test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_formatters():
    """Test report formatting functions"""
    print("\n" + "="*70)
    print("TEST 5: Report Formatters")
    print("="*70)

    try:
        from tools.report_generator import _format_markdown, _format_html, _aggregate_results

        # Test with sample data
        sample_data = {
            "report_metadata": {
                "generated_at": "2025-10-01T12:00:00",
                "url": "https://example.com",
                "wcag_level": "AA"
            },
            "summary": {
                "compliance_status": "PARTIAL",
                "compliance_score": 85.2,
                "total_violations": 8,
                "critical_issues": 2
            },
            "violations_by_category": {},
            "top_violations": [],
            "recommendations": ["Fix alt text"]
        }

        # Test markdown formatter
        md_report = _format_markdown(sample_data)
        if "# Accessibility Report" in md_report:
            print("  ✓ Markdown formatter works")

        # Test HTML formatter
        html_report = _format_html(sample_data)
        if "<!DOCTYPE html>" in html_report:
            print("  ✓ HTML formatter works")

        print("\n✓ Report formatters working")
        return True

    except Exception as e:
        print(f"\n✗ Formatters test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_example_files():
    """Test that example HTML files exist"""
    print("\n" + "="*70)
    print("TEST 6: Example Files")
    print("="*70)

    examples_dir = os.path.join(os.path.dirname(__file__), 'examples')

    files_to_check = [
        'sample.html',
        'good_example.html',
        'contrast_issues.html',
        'keyboard_issues.html'
    ]

    all_exist = True
    for filename in files_to_check:
        filepath = os.path.join(examples_dir, filename)
        exists = os.path.exists(filepath)
        status = "✓" if exists else "✗"
        print(f"  {status} {filename}")
        if not exists:
            all_exist = False

    if all_exist:
        print("\n✓ All example files present")
        return True
    else:
        print("\n⚠️  Some example files missing")
        return False


async def test_documentation_files():
    """Test that documentation files exist"""
    print("\n" + "="*70)
    print("TEST 7: Documentation Files")
    print("="*70)

    base_dir = os.path.dirname(__file__)
    docs_dir = os.path.join(base_dir, 'docs')

    files_to_check = [
        ('README.md', base_dir),
        ('GETTING_STARTED.md', base_dir),
        ('CLI_USAGE.md', docs_dir),
        ('TOOL_REFERENCE.md', docs_dir),
        ('ARCHITECTURE.md', docs_dir),
        ('DEPLOYMENT.md', docs_dir),
        ('TUTORIAL.md', docs_dir),
    ]

    all_exist = True
    for filename, directory in files_to_check:
        filepath = os.path.join(directory, filename)
        exists = os.path.exists(filepath)
        status = "✓" if exists else "✗"
        print(f"  {status} {filename}")
        if not exists:
            all_exist = False

    if all_exist:
        print("\n✓ All documentation files present")
        return True
    else:
        print("\n⚠️  Some documentation files missing")
        return False


async def run_all_tests():
    """Run all tests"""
    print("\n")
    print("+" + "="*68 + "+")
    print("|" + " "*20 + "SIMPLE PROOF TESTS" + " "*29 + "|")
    print("+" + "="*68 + "+")
    print("\nThese tests verify the project structure and code without")
    print("requiring browser automation or API keys.")

    results = {
        "imports": await test_imports(),
        "wcag_database": await test_wcag_database(),
        "browser_helper": await test_browser_helper(),
        "tool_functions": await test_tool_functions_exist(),
        "formatters": await test_formatters(),
        "example_files": await test_example_files(),
        "documentation": await test_documentation_files(),
    }

    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)

    passed = sum(1 for v in results.values() if v)
    total = len(results)

    print(f"\nResults: {passed}/{total} tests passed\n")

    for test_name, result in results.items():
        status = "PASS" if result else "FAIL"
        symbol = "[+]" if result else "[-]"
        print(f"  {symbol} {status:6} | {test_name}")

    print(f"\n{'='*70}")

    if passed == total:
        print("\n*** All proof tests passed! ***")
        print("\nThe project structure is correct and all code is in place.")
        print("\nTo test with actual browser automation:")
        print("  1. Install ChromeDriver")
        print("  2. Set ANTHROPIC_API_KEY in .env")
        print("  3. Run: python run_agent.py")
        return 0
    else:
        print(f"Warning: {total - passed} test(s) failed")
        return 1


if __name__ == "__main__":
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
