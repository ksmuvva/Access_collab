# Accessibility MCP POC

An AI-powered accessibility testing tool built with Model Context Protocol (MCP) and Claude Agent SDK. This POC provides automated WCAG 2.2 compliance checking through a CLI agent interface.

## 🎯 Project Overview

This project consists of two main components:

1. **MCP Server** - Python-based server exposing accessibility checking tools
2. **CLI Agent** - AI agent that interprets natural language prompts and routes to MCP tools

### Features

- ✅ **Text Alternatives** - Checks images, buttons, form labels (WCAG 1.1.1)
- ✅ **Keyboard Accessible** - Validates keyboard navigation and focus (WCAG 2.1.x, 2.4.7)
- ✅ **Distinguishable** - Checks color contrast and visual presentation (WCAG 1.4.x)
- ✅ **Navigable** - Validates page structure, headings, landmarks (WCAG 2.4.x)
- ✅ **Comprehensive Reports** - JSON, Markdown, and HTML output formats

### Accessibility Tools Integrated

- **axe-core** - Industry-standard accessibility testing engine
- **Selenium WebDriver** - Browser automation for live page scanning
- *Pa11y integration planned for future phases*

## 📁 Project Structure

```
accessibility-mcp-poc/
├── mcp_server/              # MCP Server implementation
│   ├── server.py           # Main MCP server
│   ├── tools/              # Accessibility checking tools
│   │   ├── text_alternatives.py
│   │   ├── keyboard_accessible.py
│   │   ├── distinguishable.py
│   │   ├── navigable.py
│   │   └── report_generator.py
│   ├── utils/              # Helper utilities
│   │   ├── wcag_guidelines.py
│   │   └── browser_helper.py
│   └── requirements.txt
├── agent/                  # CLI Agent ✅
│   ├── cli.py              # Interactive CLI interface
│   ├── cli_agent.py        # Agent logic
│   ├── mcp_client.py       # MCP client
│   ├── formatters.py       # Output formatting
│   ├── config.py           # Configuration
│   └── requirements.txt
├── tests/                  # Test suite
├── examples/               # Sample HTML files for testing
│   └── sample.html
└── docs/                   # Documentation
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.10 or higher
- Chrome/Chromium browser (for Selenium)
- Anthropic API key (for CLI agent)

### Step 1: Install Dependencies

```bash
cd accessibility-mcp-poc

# Install MCP server dependencies
cd mcp_server
pip install -r requirements.txt

# Install CLI agent dependencies
cd ../agent
pip install -r requirements.txt
```

### Step 2: Install ChromeDriver

```bash
# Windows (using Chocolatey)
choco install chromedriver

# Mac (using Homebrew)
brew install chromedriver

# Or download from: https://chromedriver.chromium.org/
```

### Step 3: Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env and add your Anthropic API key
# ANTHROPIC_API_KEY=your_api_key_here
```

### Step 4: Test Installation

```bash
# Test MCP server
python tests/test_tools.py

# Test agent integration
python tests/test_agent_integration.py
```

## 🎮 Quick Start - CLI Agent

### Start the Agent

```bash
python run_agent.py
```

### Example Usage

```
> Check accessibility for https://example.com

🔍 Analyzing request...

═══════════════════════════════════════════════════════════════════
                    ACCESSIBILITY REPORT
═══════════════════════════════════════════════════════════════════

📊 Compliance Score: 85.2%
⚠️ Status: PARTIAL
🔴 Total Violations: 8
✅ Passed Checks: 45

[... detailed results ...]

> Check color contrast on https://example.com

[... contrast results ...]

> exit
```

### Example Prompts

- `Check accessibility for https://example.com`
- `Scan https://mysite.com for keyboard issues`
- `Generate WCAG AA report for https://example.com`
- `Check color contrast on https://mysite.com`

See [CLI Usage Guide](docs/CLI_USAGE.md) for detailed instructions.

## 🔧 MCP Server Tools

### 1. scan_text_alternatives

Checks for text alternatives (WCAG 1.1.1)

**Parameters:**
- `url` (string): URL to scan
- `html_content` (string, optional): Raw HTML instead of URL
- `level` (string): WCAG level (A, AA, AAA) - default: AA

**Checks:**
- Images without alt text
- Form inputs without labels
- Buttons without accessible names
- ARIA labels
- Image maps

### 2. scan_keyboard_accessible

Checks keyboard accessibility (WCAG 2.1.x, 2.4.7)

**Parameters:** Same as above

**Checks:**
- Focus indicators
- Tab order
- Keyboard traps
- Skip links
- Focusable hidden elements

### 3. scan_distinguishable

Checks visual distinguishability (WCAG 1.4.x)

**Parameters:** Same as above

**Checks:**
- Color contrast (4.5:1 for AA, 7:1 for AAA)
- Use of color alone
- Text resizing
- Viewport configuration

### 4. scan_navigable

Checks navigation and structure (WCAG 2.4.x)

**Parameters:** Same as above

**Checks:**
- Page titles
- Heading hierarchy
- Landmarks
- Skip links
- Duplicate IDs

### 5. generate_accessibility_report

Generates comprehensive report

**Parameters:**
- `url` (string, required): URL to scan
- `scan_types` (array): Types to include - default: ["all"]
  - Options: "text_alternatives", "keyboard", "distinguishable", "navigable", "all"
- `level` (string): WCAG level - default: AA
- `format` (string): Output format - default: json
  - Options: "json", "markdown", "html"

## 📊 Usage Examples

### Example 1: Scan a URL

```python
# Using the MCP server programmatically
import asyncio
from mcp_server.tools.text_alternatives import scan_text_alternatives

async def test_scan():
    result = await scan_text_alternatives(
        url="https://example.com",
        level="AA"
    )
    print(result)

asyncio.run(test_scan())
```

### Example 2: Scan HTML Content

```python
from mcp_server.tools.keyboard_accessible import scan_keyboard_accessible

html = """
<!DOCTYPE html>
<html lang="en">
<head><title>Test</title></head>
<body>
    <button>Click Me</button>
    <input type="text" placeholder="Name">
</body>
</html>
"""

result = await scan_keyboard_accessible(html_content=html, level="AA")
```

### Example 3: Generate Full Report

```python
from mcp_server.tools.report_generator import generate_accessibility_report

report = await generate_accessibility_report(
    url="https://example.com",
    scan_types=["all"],
    level="AA",
    format="markdown"
)
print(report)
```

## 🧪 Testing with Sample File

Test the tools with the included sample HTML:

```python
from mcp_server.tools.text_alternatives import scan_text_alternatives

# Load sample HTML
with open("examples/sample.html", "r") as f:
    html_content = f.read()

result = await scan_text_alternatives(html_content=html_content)
```

The sample file intentionally includes accessibility issues for testing:
- Images without alt text
- Low contrast text
- Missing form labels
- Empty buttons and links
- Incorrect heading hierarchy

## 📈 Output Format

### JSON Output Structure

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
    "passed_checks": 5
  },
  "violations": [...],
  "recommendations": [...]
}
```

### Report Output

Full reports include:
- Compliance status (PASS/PARTIAL/FAIL)
- Compliance score (percentage)
- Violations by category
- Top 10 violations by impact
- Actionable recommendations
- Detailed results per scan

## 🎯 WCAG 2.2 Coverage

### Level A (Current Implementation)
- ✅ 1.1.1 Non-text Content
- ✅ 2.1.1 Keyboard
- ✅ 2.1.2 No Keyboard Trap
- ✅ 2.4.1 Bypass Blocks
- ✅ 2.4.2 Page Titled
- ✅ 2.4.3 Focus Order
- ✅ 2.4.4 Link Purpose

### Level AA (Current Implementation)
- ✅ 1.4.3 Contrast (Minimum)
- ✅ 1.4.4 Resize Text
- ✅ 1.4.11 Non-text Contrast
- ✅ 2.4.6 Headings and Labels
- ✅ 2.4.7 Focus Visible
- ✅ 4.1.3 Status Messages

## 🔄 Development Status

### ✅ Phase 1: MCP Server Foundation (COMPLETED)
- [x] Project structure
- [x] MCP server with python-sdk
- [x] Tool schemas and interfaces
- [x] WCAG 2.2 guideline mapping
- [x] Browser helper utilities

### ✅ Phase 2: Tool Implementation (COMPLETED)
- [x] scan_text_alternatives tool
- [x] scan_keyboard_accessible tool
- [x] scan_distinguishable tool
- [x] scan_navigable tool
- [x] generate_accessibility_report tool
- [x] axe-core integration
- [x] Report formatters (JSON, Markdown, HTML)

### 🚧 Phase 3: CLI Agent (NEXT)
- [ ] Initialize agent with claude-agent-sdk-python
- [ ] Connect agent to MCP server
- [ ] Implement prompt interpretation
- [ ] Build interactive CLI loop

### 📋 Phase 4: Polish & Testing
- [ ] Error handling and logging
- [ ] Unit and integration tests
- [ ] Sample URLs and test cases
- [ ] Documentation and examples

### 🔮 Future Enhancements
- [ ] Pa11y integration
- [ ] Additional WCAG guidelines
- [ ] Custom rule definitions
- [ ] CI/CD integration
- [ ] Web dashboard

## 🤝 Contributing

This is a POC project. Contributions and suggestions are welcome!

## 📄 License

MIT License

## 🔗 Resources

- [WCAG 2.2 Guidelines](https://www.w3.org/WAI/WCAG22/quickref/)
- [axe-core Documentation](https://github.com/dequelabs/axe-core)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python)

## 📧 Support

For issues or questions, please open an issue in the repository.
