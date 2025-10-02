# Getting Started with Accessibility MCP

## Quick Start Guide

### Prerequisites

Before you begin, ensure you have:

- ✅ Python 3.10 or higher
- ✅ Chrome or Chromium browser
- ✅ ChromeDriver (will be installed automatically)
- ✅ Anthropic API key (for Phase 3 - CLI agent)

---

## Installation

### Step 1: Navigate to Project

```bash
cd accessibility-mcp-poc
```

### Step 2: Set Up MCP Server

```bash
cd mcp_server

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Configure Environment

```bash
# Copy example environment file
cp ../.env.example ../.env

# Edit .env and add your configuration
# (API key not needed until Phase 3)
```

Example `.env`:
```
ANTHROPIC_API_KEY=your_key_here
HEADLESS_BROWSER=true
BROWSER_TIMEOUT=30000
```

---

## Testing the MCP Server

### Run the Test Suite

```bash
cd ../tests
python test_tools.py
```

Expected output:
```
╔══════════════════════════════════════════════════════════╗
║               Accessibility MCP Tests                    ║
╚══════════════════════════════════════════════════════════╝

============================================================
Testing: scan_text_alternatives
============================================================

✓ Scan completed
  Total violations: 3
  Total issues: 5
  Critical issues: 2

  Violations found:
    - image-alt: Images must have alternate text
    - button-name: Buttons must have discernible text
    - label: Form elements must have labels

  Recommendations:
    - Add meaningful alt text to all images...
    - Ensure all buttons have accessible names...

============================================================
Test Summary
============================================================
  ✓ PASS   | text_alternatives
  ✓ PASS   | keyboard_accessible
  ✓ PASS   | distinguishable
  ✓ PASS   | navigable
  ⊘ SKIP   | report_generator

Total: 4/5 tests passed

🎉 All tests passed!
```

---

## Using the MCP Server Programmatically

### Example 1: Scan a URL for Text Alternatives

```python
import asyncio
from mcp_server.tools.text_alternatives import scan_text_alternatives

async def main():
    result = await scan_text_alternatives(
        url="https://example.com",
        level="AA"
    )

    print(f"Total violations: {result['summary']['total_violations']}")
    print(f"Critical issues: {result['summary']['critical_issues']}")

    print("\nRecommendations:")
    for rec in result['recommendations']:
        print(f"  • {rec}")

asyncio.run(main())
```

### Example 2: Scan HTML Content

```python
from mcp_server.tools.keyboard_accessible import scan_keyboard_accessible

html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Test Page</title>
</head>
<body>
    <h1>My Page</h1>
    <button>Click Me</button>
    <input type="text" placeholder="Name">
</body>
</html>
"""

async def main():
    result = await scan_keyboard_accessible(
        html_content=html,
        level="AA"
    )
    print(result)

asyncio.run(main())
```

### Example 3: Generate Full Report

```python
from mcp_server.tools.report_generator import generate_accessibility_report

async def main():
    # Generate JSON report
    json_report = await generate_accessibility_report(
        url="https://example.com",
        scan_types=["all"],
        level="AA",
        format="json"
    )

    # Or generate Markdown report
    md_report = await generate_accessibility_report(
        url="https://example.com",
        scan_types=["all"],
        level="AA",
        format="markdown"
    )

    # Save to file
    with open("accessibility-report.md", "w") as f:
        f.write(md_report)

    print("✓ Report saved to accessibility-report.md")

asyncio.run(main())
```

### Example 4: Scan with Sample HTML

```python
from mcp_server.tools.text_alternatives import scan_text_alternatives

async def main():
    # Load sample HTML from examples/
    with open("examples/sample.html", "r") as f:
        html = f.read()

    result = await scan_text_alternatives(html_content=html)

    # This should find several violations
    print(f"Found {result['summary']['total_violations']} violation types")

asyncio.run(main())
```

---

## Starting the MCP Server

### Method 1: Using run_server.py

```bash
cd mcp_server
python run_server.py
```

Output:
```
============================================================
Accessibility MCP Server
WCAG 2.2 Compliance Checker
============================================================

Starting server...
Available tools:
  - scan_text_alternatives
  - scan_keyboard_accessible
  - scan_distinguishable
  - scan_navigable
  - generate_accessibility_report

Server ready for connections via stdio transport
============================================================
```

### Method 2: Directly

```bash
python -m mcp_server.server
```

---

## Understanding the Output

### Tool Output Structure

All tools return JSON with this structure:

```json
{
  "tool": "scan_text_alternatives",
  "wcag_guideline": "1.1.1",
  "scan_level": "AA",
  "url": "https://example.com",
  "summary": {
    "total_violations": 3,
    "total_issues": 8,
    "critical_issues": 2,
    "passed_checks": 12
  },
  "violations": [
    {
      "rule_id": "image-alt",
      "description": "Images must have alternate text",
      "impact": "critical",
      "node_count": 3,
      "wcag_guidelines": ["1.1.1"],
      "nodes": [
        {
          "html": "<img src=\"logo.png\">",
          "target": ["#logo"],
          "failure_summary": "Fix any of the following: Element has no alt attribute"
        }
      ]
    }
  ],
  "recommendations": [
    "Add meaningful alt text to all images. Use alt='' for decorative images."
  ]
}
```

### Report Output Structure

```json
{
  "report_metadata": {
    "generated_at": "2025-10-01T12:00:00",
    "url": "https://example.com",
    "wcag_level": "AA"
  },
  "summary": {
    "compliance_status": "PARTIAL",
    "compliance_score": 78.5,
    "total_violations": 12,
    "critical_issues": 3
  },
  "violations_by_category": {
    "text_alternatives": 3,
    "keyboard": 2,
    "distinguishable": 5,
    "navigable": 2
  },
  "top_violations": [...],
  "recommendations": [...]
}
```

---

## Common Use Cases

### Use Case 1: Quick WCAG AA Check

```python
from mcp_server.tools.report_generator import generate_accessibility_report

# Quick scan with defaults
report = await generate_accessibility_report(
    url="https://mysite.com"
)
```

### Use Case 2: Focus on Specific Issue

```python
# Only check color contrast
from mcp_server.tools.distinguishable import scan_distinguishable

result = await scan_distinguishable(
    url="https://mysite.com",
    level="AAA"  # Stricter contrast requirements
)
```

### Use Case 3: Pre-deployment Check

```python
# Scan multiple aspects before deployment
from mcp_server.tools.text_alternatives import scan_text_alternatives
from mcp_server.tools.keyboard_accessible import scan_keyboard_accessible

text_result = await scan_text_alternatives(url="https://staging.mysite.com")
keyboard_result = await scan_keyboard_accessible(url="https://staging.mysite.com")

# Fail deployment if critical issues found
if (text_result['summary']['critical_issues'] > 0 or
    keyboard_result['summary']['critical_issues'] > 0):
    print("❌ Critical accessibility issues found. Deployment blocked.")
    sys.exit(1)
else:
    print("✅ No critical issues. Deployment approved.")
```

### Use Case 4: Compare Before/After

```python
# Before fix
before = await scan_text_alternatives(url="https://mysite.com/old")

# After fix
after = await scan_text_alternatives(url="https://mysite.com/new")

# Compare
improvement = before['summary']['total_issues'] - after['summary']['total_issues']
print(f"Fixed {improvement} issues!")
```

---

## Troubleshooting

### Issue: ChromeDriver not found

**Solution:**
```bash
# Windows (Chocolatey)
choco install chromedriver

# Mac (Homebrew)
brew install chromedriver

# Or manually download from:
# https://chromedriver.chromium.org/
```

### Issue: "Browser not started"

**Solution:**
Make sure Chrome is installed and ChromeDriver version matches Chrome version.

```bash
# Check Chrome version
google-chrome --version  # Linux
chrome --version         # Mac
# Windows: Settings → About Chrome

# Install matching ChromeDriver
```

### Issue: Timeout errors

**Solution:**
Increase timeout in `.env`:
```
BROWSER_TIMEOUT=60000  # 60 seconds
```

### Issue: Import errors

**Solution:**
Ensure virtual environment is activated and dependencies installed:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

---

## Next Steps

### Current Status: Phase 1 & 2 Complete ✅

You can now:
- ✅ Run accessibility scans programmatically
- ✅ Generate comprehensive reports
- ✅ Test with sample HTML files
- ✅ Integrate into Python applications

### Coming Soon: Phase 3 - CLI Agent

In Phase 3, you'll be able to use natural language:

```bash
$ python agent.py
> Check accessibility for https://example.com
> Scan this page for color contrast issues
> Generate a WCAG 2.2 Level AA report
```

---

## Resources

### Documentation
- [README.md](README.md) - Main project documentation
- [TOOL_REFERENCE.md](docs/TOOL_REFERENCE.md) - Detailed tool guide
- [ARCHITECTURE.md](docs/ARCHITECTURE.md) - System architecture
- [PROJECT_STATUS.md](PROJECT_STATUS.md) - Development progress

### Sample Files
- [examples/sample.html](examples/sample.html) - Test HTML with issues
- [tests/test_tools.py](tests/test_tools.py) - Test suite examples

### External Resources
- [WCAG 2.2 Guidelines](https://www.w3.org/WAI/WCAG22/quickref/)
- [axe-core Documentation](https://github.com/dequelabs/axe-core)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)

---

## Support

### Questions?

1. Check the [TOOL_REFERENCE.md](docs/TOOL_REFERENCE.md) for tool-specific help
2. Review [ARCHITECTURE.md](docs/ARCHITECTURE.md) for technical details
3. Look at examples in [tests/test_tools.py](tests/test_tools.py)

### Found a Bug?

File an issue with:
- Description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Error messages

---

## Quick Reference

### Available Tools

| Tool | WCAG | Description |
|------|------|-------------|
| `scan_text_alternatives` | 1.1.1 | Alt text, labels, ARIA |
| `scan_keyboard_accessible` | 2.1.x | Keyboard navigation |
| `scan_distinguishable` | 1.4.x | Color contrast |
| `scan_navigable` | 2.4.x | Structure, headings |
| `generate_accessibility_report` | All | Comprehensive report |

### Common Commands

```bash
# Install
pip install -r mcp_server/requirements.txt

# Test
python tests/test_tools.py

# Run server
python mcp_server/run_server.py

# Scan (programmatically)
python -c "import asyncio; from mcp_server.tools.text_alternatives import scan_text_alternatives; asyncio.run(scan_text_alternatives(url='https://example.com'))"
```

---

**Ready to build accessible web experiences! 🚀**

For detailed information, see [README.md](README.md)
