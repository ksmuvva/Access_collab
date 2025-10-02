# CLI Agent Usage Guide

## Overview

The Accessibility CLI Agent provides a natural language interface for testing web accessibility. Simply type what you want to check, and the agent will interpret your request and run the appropriate scans.

---

## Installation

### 1. Install Dependencies

```bash
# Install MCP server dependencies
cd mcp_server
pip install -r requirements.txt

# Install agent dependencies
cd ../agent
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env and add your Anthropic API key
# ANTHROPIC_API_KEY=your_api_key_here
```

### 3. Verify Installation

```bash
# Test MCP server
python tests/test_tools.py

# Test agent integration
python tests/test_agent_integration.py
```

---

## Starting the Agent

### Method 1: Using the runner script

```bash
python run_agent.py
```

### Method 2: Directly

```bash
cd agent
python cli.py
```

---

## Using the Agent

### Interactive Mode

When you start the agent, you'll see:

```
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║         🌐 Accessibility CLI Agent                               ║
║         WCAG 2.2 Compliance Testing                              ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

Powered by:
  • MCP (Model Context Protocol)
  • Claude AI
  • axe-core

Type 'help' for usage information or 'exit' to quit.

>
```

Simply type your request at the `>` prompt.

---

## Example Prompts

### Basic Scans

```bash
# Comprehensive scan
> Check accessibility for https://example.com

# Specific check
> Scan https://mysite.com for keyboard navigation issues

# Color contrast check
> Check color contrast on https://example.com

# Alt text check
> Test text alternatives for https://example.com

# Structure check
> Check headings and navigation on https://example.com
```

### WCAG Levels

```bash
# Level A (minimum)
> Check WCAG Level A compliance for https://example.com

# Level AA (standard) - default
> Check WCAG AA for https://example.com

# Level AAA (enhanced)
> Check WCAG AAA compliance for https://example.com
```

### Report Formats

```bash
# JSON report (default)
> Generate accessibility report for https://example.com

# Markdown report
> Generate markdown report for https://example.com

# HTML report
> Generate HTML report for https://example.com
```

---

## Special Commands

### help
Shows detailed help information

```bash
> help
```

### tools
Lists all available MCP tools

```bash
> tools
```

### clear
Clears the terminal screen

```bash
> clear
```

### exit
Exits the agent

```bash
> exit
```

Or use: `quit`, `q`, or press `Ctrl+C`

---

## Understanding Results

### Scan Output Format

When you run a scan, you'll see:

```
═══════════════════════════════════════════════════════════════════
  Scan Text Alternatives
═══════════════════════════════════════════════════════════════════

📍 URL: https://example.com
📋 WCAG: 1.1.1
🎯 Level: AA

──────────────────────────────────────────────────────────────────
SUMMARY
──────────────────────────────────────────────────────────────────

✅ PASS
  Total Violations:    3
  Total Issues:        8
  Critical Issues:     2
  Passed Checks:       15

──────────────────────────────────────────────────────────────────
TOP VIOLATIONS
──────────────────────────────────────────────────────────────────

1. 🔴 Images must have alternate text
   Rule: image-alt
   Impact: CRITICAL
   Affected: 3 element(s)
   WCAG: 1.1.1

2. 🟠 Buttons must have discernible text
   Rule: button-name
   Impact: SERIOUS
   Affected: 2 element(s)
   WCAG: 4.1.2

──────────────────────────────────────────────────────────────────
💡 RECOMMENDATIONS
──────────────────────────────────────────────────────────────────

1. Add meaningful alt text to all images. Use alt='' for decorative images.
2. Ensure all buttons have accessible names using text content or aria-label.
```

### Impact Levels

- 🔴 **CRITICAL** - Blocks some users completely (fix immediately)
- 🟠 **SERIOUS** - Significant barrier (fix soon)
- 🟡 **MODERATE** - Noticeable issue (fix eventually)
- 🔵 **MINOR** - Small inconvenience (low priority)

### Compliance Status

- ✅ **PASS** - No violations found
- ⚠️ **PARTIAL** - Some violations, but no critical issues
- ❌ **FAIL** - Has critical issues

---

## Report Output

### Comprehensive Report

When you generate a full report:

```
╔═══════════════════════════════════════════════════════════════╗
║                    ACCESSIBILITY REPORT                        ║
╚═══════════════════════════════════════════════════════════════╝

📅 Generated: 2025-10-01T12:00:00
📍 URL: https://example.com
🎯 WCAG Level: AA
✅ Scans Completed: 4

──────────────────────────────────────────────────────────────────
OVERALL SUMMARY
──────────────────────────────────────────────────────────────────

⚠️ Status: PARTIAL
📊 Compliance Score: 78.5%
🔴 Total Violations: 12
⚠️  Critical Issues: 3
✅ Passed Checks: 47

──────────────────────────────────────────────────────────────────
VIOLATIONS BY CATEGORY
──────────────────────────────────────────────────────────────────

Text Alternatives         ████ 4
Keyboard                  ██ 2
Distinguishable          █████ 5
Navigable                ██ 2

──────────────────────────────────────────────────────────────────
TOP VIOLATIONS (by impact)
──────────────────────────────────────────────────────────────────

1. 🔴 Images must have alternate text
   Rule: image-alt
   Category: text_alternatives
   Affected: 3 element(s)
   WCAG: 1.1.1

...
```

---

## Workflow Examples

### Example 1: Quick Check Before Deployment

```bash
> Check accessibility for https://staging.myapp.com

# Review results
# If critical issues found, fix before deploying
```

### Example 2: Focused Testing

```bash
# First, check specific areas
> Check color contrast on https://myapp.com
> Scan keyboard navigation for https://myapp.com

# Then generate full report
> Generate markdown report for https://myapp.com
```

### Example 3: WCAG Compliance Audit

```bash
# Run comprehensive audit
> Generate WCAG 2.2 Level AA report for https://mysite.com

# Save results for documentation
# (Copy output to file or use > redirect)
```

---

## Saving Reports

### Method 1: Copy from Terminal

Simply select and copy the output from your terminal.

### Method 2: Redirect Output (Future)

```bash
# JSON
python run_agent.py --url https://example.com --format json > report.json

# Markdown
python run_agent.py --url https://example.com --format markdown > report.md

# HTML
python run_agent.py --url https://example.com --format html > report.html
```

---

## Troubleshooting

### "ANTHROPIC_API_KEY not found"

**Solution:**
1. Create `.env` file in project root
2. Add: `ANTHROPIC_API_KEY=your_key_here`
3. Get key from: https://console.anthropic.com/

### "Failed to connect to MCP server"

**Solution:**
1. Check MCP server dependencies installed:
   ```bash
   cd mcp_server
   pip install -r requirements.txt
   ```

2. Test server directly:
   ```bash
   python mcp_server/server.py
   ```

### "ChromeDriver not found"

**Solution:**
Install ChromeDriver:
```bash
# Windows (Chocolatey)
choco install chromedriver

# Mac (Homebrew)
brew install chromedriver

# Or download from: https://chromedriver.chromium.org/
```

### Connection Timeout

**Solution:**
Increase timeout in `.env`:
```
BROWSER_TIMEOUT=60000
```

### Agent Not Understanding Prompts

**Solution:**
Try being more specific:
- ✅ "Check accessibility for https://example.com"
- ❌ "Check this site"

Always include the full URL.

---

## Tips & Best Practices

### 1. Be Specific

Instead of: "check my site"
Use: "Check accessibility for https://mysite.com"

### 2. Specify WCAG Level

For legal compliance, specify level:
- "Check WCAG AA compliance..." (most common)
- "Check WCAG AAA..." (higher standard)

### 3. Focus Testing

For faster results, specify what to check:
- "Check keyboard navigation..."
- "Check color contrast..."

### 4. Generate Reports

For documentation, generate reports:
- "Generate markdown report..."
- Save to file for records

### 5. Regular Testing

- Test on every deploy
- Test after UI changes
- Test new features

---

## Keyboard Shortcuts

- **Ctrl+C** - Interrupt current operation or exit
- **Up/Down** - Navigate command history (if supported)
- **Ctrl+L** - Clear screen (use 'clear' command)

---

## Advanced Usage

### Testing Local HTML Files

Currently, the agent expects URLs. For local files:

```bash
# Start a local server first
python -m http.server 8000

# Then scan
> Check accessibility for http://localhost:8000/mypage.html
```

### Batch Testing (Future)

```bash
# Multiple URLs
> Check accessibility for:
  - https://mysite.com
  - https://mysite.com/about
  - https://mysite.com/contact
```

---

## What the Agent Can Do

### ✅ Supported

- Scan live websites via URL
- Check WCAG 2.2 compliance (A, AA, AAA)
- Test specific accessibility aspects
- Generate comprehensive reports
- Explain violations and recommendations
- Multiple output formats

### 🚧 Planned

- Scan local HTML files directly
- Batch URL processing
- Historical comparison
- Save report files automatically
- Custom rule definitions

---

## Getting Help

### In the Agent

```bash
> help
```

### Documentation

- [README.md](../README.md) - Project overview
- [TOOL_REFERENCE.md](TOOL_REFERENCE.md) - Tool details
- [ARCHITECTURE.md](ARCHITECTURE.md) - Technical details

### Resources

- [WCAG 2.2](https://www.w3.org/WAI/WCAG22/quickref/)
- [axe-core Rules](https://github.com/dequelabs/axe-core/blob/develop/doc/rule-descriptions.md)

---

## Example Session

```
$ python run_agent.py

╔══════════════════════════════════════════════════════════════════╗
║         🌐 Accessibility CLI Agent                               ║
╚══════════════════════════════════════════════════════════════════╝

🔧 Initializing agent...
✅ Agent ready!

> Check accessibility for https://example.com

🔍 Analyzing request...

═══════════════════════════════════════════════════════════════════
  Generate Accessibility Report
═══════════════════════════════════════════════════════════════════

📊 Compliance Score: 85.2%
⚠️ Status: PARTIAL
🔴 Total Violations: 8
✅ Passed Checks: 45

[... detailed results ...]

> Check color contrast

Please provide a URL to scan. For example:
Check accessibility for https://example.com

> Check color contrast on https://example.com

🔍 Analyzing request...

[... contrast results ...]

> exit

👋 Goodbye!
```

---

**Ready to test accessibility with natural language! 🚀**
