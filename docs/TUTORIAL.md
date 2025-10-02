# Complete Tutorial: Accessibility MCP from Zero to Hero

## Introduction

Welcome to the complete tutorial for the Accessibility MCP! This guide will take you from installation to advanced usage, with real-world examples and best practices.

**What you'll learn:**
- Install and configure the system
- Run your first accessibility scan
- Interpret results
- Fix common issues
- Integrate into your workflow

**Time required:** 30-45 minutes

---

## Part 1: Getting Started (10 minutes)

### Step 1.1: Install Prerequisites

**Windows:**
```powershell
# Install Chocolatey (if not installed)
# Visit: https://chocolatey.org/install

# Install Chrome and ChromeDriver
choco install googlechrome chromedriver

# Install Python
choco install python310
```

**macOS:**
```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Chrome and ChromeDriver
brew install --cask google-chrome
brew install chromedriver

# Install Python
brew install python@3.10
```

**Linux (Ubuntu/Debian):**
```bash
# Install Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt-get install -f

# Install ChromeDriver
sudo apt install chromium-chromedriver

# Python should be pre-installed, verify:
python3 --version
```

### Step 1.2: Get an Anthropic API Key

1. Visit https://console.anthropic.com/
2. Sign up or log in
3. Navigate to API Keys
4. Create a new key
5. Copy and save it securely

### Step 1.3: Download the Project

```bash
# Clone the repository
git clone https://github.com/your-org/accessibility-mcp-poc.git
cd accessibility-mcp-poc
```

### Step 1.4: Install Dependencies

```bash
# Install MCP server dependencies
cd mcp_server
pip install -r requirements.txt

# Install agent dependencies
cd ../agent
pip install -r requirements.txt

# Return to project root
cd ..
```

### Step 1.5: Configure

```bash
# Copy environment template
cp .env.example .env

# Edit .env file
# Replace 'your_api_key_here' with your actual Anthropic API key
```

**Verify installation:**
```bash
python tests/test_tools.py
```

If all tests pass, you're ready to go! ✅

---

## Part 2: Your First Scan (5 minutes)

### Step 2.1: Start the Agent

```bash
python run_agent.py
```

You'll see the welcome screen:
```
╔══════════════════════════════════════════════════════════════════╗
║         🌐 Accessibility CLI Agent                               ║
╚══════════════════════════════════════════════════════════════════╝

✅ Agent ready!

>
```

### Step 2.2: Run a Simple Scan

Type at the `>` prompt:
```
Check accessibility for https://example.com
```

**What happens:**
1. Agent interprets your request
2. Connects to MCP server
3. Runs comprehensive scan
4. Returns formatted results

**Example output:**
```
═══════════════════════════════════════════════════════════════════
                    ACCESSIBILITY REPORT
═══════════════════════════════════════════════════════════════════

📊 Compliance Score: 85.2%
⚠️ Status: PARTIAL
🔴 Total Violations: 8
✅ Passed Checks: 45

──────────────────────────────────────────────────────────────────
TOP VIOLATIONS
──────────────────────────────────────────────────────────────────

1. 🔴 Images must have alternate text
   Rule: image-alt
   Impact: CRITICAL
   Affected: 3 element(s)
   WCAG: 1.1.1

2. 🟠 Color contrast is insufficient
   Rule: color-contrast
   Impact: SERIOUS
   Affected: 2 element(s)
   WCAG: 1.4.3

...
```

### Step 2.3: Try Different Commands

```bash
# Get help
> help

# List available tools
> tools

# Exit
> exit
```

---

## Part 3: Understanding Results (10 minutes)

### Reading the Report

**Compliance Status:**
- ✅ **PASS** - No violations (100% compliant)
- ⚠️ **PARTIAL** - Some issues, but no critical ones
- ❌ **FAIL** - Critical accessibility blockers present

**Compliance Score:**
- Percentage of checks that passed
- Formula: (Passed / Total) × 100
- Target: 95%+ for production

**Impact Levels:**
- 🔴 **CRITICAL** - Completely blocks some users → Fix immediately
- 🟠 **SERIOUS** - Major barrier → Fix soon
- 🟡 **MODERATE** - Noticeable problem → Fix eventually
- 🔵 **MINOR** - Small inconvenience → Low priority

### Example Analysis

Let's analyze a real violation:

```
1. 🔴 Images must have alternate text
   Rule: image-alt
   Impact: CRITICAL
   Affected: 3 element(s)
   WCAG: 1.1.1

   HTML: <img src="logo.png">
   Target: #header img
   Failure: Element has no alt attribute
```

**What this means:**
- **Problem:** Image has no alt text
- **Impact:** Screen reader users can't understand the image
- **WCAG Violation:** Success Criterion 1.1.1 (Level A)
- **Fix Required:** Add descriptive alt text

**How to fix:**
```html
<!-- Before (fails) -->
<img src="logo.png">

<!-- After (passes) -->
<img src="logo.png" alt="Company logo showing a blue shield with white text">
```

---

## Part 4: Specific Scans (5 minutes)

### Scan for Specific Issues

**Check color contrast only:**
```
> Check color contrast on https://mysite.com
```

**Check keyboard navigation:**
```
> Scan keyboard navigation for https://mysite.com
```

**Check alt text:**
```
> Test text alternatives for https://mysite.com
```

**Check page structure:**
```
> Check headings and navigation on https://mysite.com
```

### Specify WCAG Level

**Level A (minimum):**
```
> Check WCAG Level A for https://mysite.com
```

**Level AA (standard - default):**
```
> Check WCAG AA for https://mysite.com
```

**Level AAA (enhanced):**
```
> Check WCAG AAA compliance for https://mysite.com
```

### Request Different Formats

**Markdown report:**
```
> Generate markdown report for https://mysite.com
```

**HTML report:**
```
> Generate HTML report for https://mysite.com
```

---

## Part 5: Fixing Issues (10 minutes)

### Fixing Common Issues

#### Issue 1: Missing Alt Text

**Problem:**
```html
<img src="product.jpg">
```

**Solution:**
```html
<!-- Meaningful image -->
<img src="product.jpg" alt="Blue running shoes with white stripes">

<!-- Decorative image -->
<img src="decorative-border.png" alt="" role="presentation">

<!-- Logo -->
<img src="logo.svg" alt="Acme Corporation logo">
```

#### Issue 2: Low Color Contrast

**Problem:**
```css
.text {
    color: #888888;
    background: #ffffff;
    /* Contrast ratio: 2.8:1 - FAILS */
}
```

**Solution:**
```css
.text {
    color: #333333;
    background: #ffffff;
    /* Contrast ratio: 12.6:1 - PASSES */
}

/* Or use a contrast checker tool */
```

#### Issue 3: Missing Form Labels

**Problem:**
```html
<input type="text" placeholder="Name">
```

**Solution:**
```html
<label for="name">Full Name:</label>
<input type="text" id="name" name="name" placeholder="John Doe">

<!-- Or use aria-label -->
<input type="text" aria-label="Full Name" placeholder="John Doe">
```

#### Issue 4: Broken Heading Hierarchy

**Problem:**
```html
<h1>Main Title</h1>
<h3>Section</h3>  <!-- Skipped h2! -->
```

**Solution:**
```html
<h1>Main Title</h1>
<h2>Section</h2>
<h3>Subsection</h3>
```

#### Issue 5: Missing Keyboard Access

**Problem:**
```html
<div onclick="handleClick()">Click me</div>
```

**Solution:**
```html
<button type="button" onclick="handleClick()">Click me</button>

<!-- Or for div: -->
<div role="button" tabindex="0" onclick="handleClick()" onkeypress="handleClick()">
    Click me
</div>
```

### Testing Your Fixes

1. Make changes to your HTML
2. Deploy to staging or localhost
3. Run scan again:
   ```
   > Check accessibility for http://localhost:3000
   ```
4. Verify issues are fixed
5. Deploy to production

---

## Part 6: Real-World Workflow (5 minutes)

### Development Workflow

**1. Before Starting:**
```bash
# Scan current state
> Check accessibility for https://mysite.com

# Save baseline
> Generate markdown report for https://mysite.com
# (Copy to baseline-report.md)
```

**2. During Development:**
```bash
# Check frequently on localhost
> Check accessibility for http://localhost:3000

# Focus on specific areas
> Check color contrast on http://localhost:3000
```

**3. Before Committing:**
```bash
# Run full scan
> Generate WCAG AA report for http://localhost:3000

# Ensure no critical issues
# Fix any violations found
```

**4. In CI/CD:**
```yaml
# .github/workflows/accessibility.yml
- name: Run accessibility check
  run: |
    python scripts/ci_scan.py https://staging.mysite.com
```

**5. Before Deployment:**
```bash
# Final check on staging
> Check WCAG AA for https://staging.mysite.com

# Verify improvements
> Generate report for https://staging.mysite.com
```

### QA Testing Checklist

- [ ] All images have alt text
- [ ] Color contrast meets WCAG AA (4.5:1)
- [ ] All forms have labels
- [ ] Heading hierarchy is correct
- [ ] Skip links present
- [ ] Keyboard navigation works
- [ ] Focus indicators visible
- [ ] No keyboard traps
- [ ] ARIA roles correct
- [ ] Page title descriptive

---

## Part 7: Advanced Usage (5 minutes)

### Batch Scanning

Create `scan_multiple.py`:
```python
import asyncio
from agent.cli_agent import AccessibilityAgent

async def scan_multiple_urls():
    urls = [
        'https://mysite.com',
        'https://mysite.com/about',
        'https://mysite.com/contact',
        'https://mysite.com/products',
    ]

    agent = AccessibilityAgent()
    await agent.initialize()

    for url in urls:
        print(f"\nScanning {url}...")
        result = await agent.process_prompt(f"Check accessibility for {url}")
        print(result)

    await agent.shutdown()

asyncio.run(scan_multiple_urls())
```

### Custom Reporting

```python
# Generate custom report
async def custom_report(url):
    agent = AccessibilityAgent()
    await agent.initialize()

    # Run all checks
    text_alt = await agent.mcp_client.call_tool(
        "scan_text_alternatives",
        {"url": url, "level": "AA"}
    )

    keyboard = await agent.mcp_client.call_tool(
        "scan_keyboard_accessible",
        {"url": url, "level": "AA"}
    )

    # Process results
    critical_issues = (
        text_alt['summary']['critical_issues'] +
        keyboard['summary']['critical_issues']
    )

    if critical_issues > 0:
        print(f"❌ FAILED: {critical_issues} critical issues")
        exit(1)
    else:
        print("✅ PASSED: No critical issues")
        exit(0)

    await agent.shutdown()
```

### Integration with Testing Frameworks

```python
# pytest integration
import pytest
from agent.cli_agent import AccessibilityAgent

@pytest.mark.asyncio
async def test_homepage_accessibility():
    agent = AccessibilityAgent()
    await agent.initialize()

    result = await agent.mcp_client.call_tool(
        "scan_text_alternatives",
        {"url": "https://mysite.com", "level": "AA"}
    )

    assert result['summary']['critical_issues'] == 0, \
        f"Found {result['summary']['critical_issues']} critical issues"

    await agent.shutdown()
```

---

## Part 8: Best Practices (5 minutes)

### Development Best Practices

**1. Test Early and Often**
- Don't wait until the end
- Check each component as you build
- Fix issues immediately

**2. Use Semantic HTML**
```html
<!-- Good -->
<header>
<main>
<nav>
<footer>

<!-- Avoid -->
<div class="header">
<div class="main">
```

**3. Progressive Enhancement**
- Start with accessible base
- Add features progressively
- Test at each step

**4. Mobile-First**
- Test on mobile devices
- Ensure touch targets are 44x44px minimum
- Test with screen readers

**5. Automated + Manual**
- Use this tool for automated checks
- Also test manually with:
  - Keyboard only
  - Screen reader
  - Browser zoom at 200%

### Team Workflow

**Developers:**
- Run scans before committing
- Fix issues in development
- Document any limitations

**QA Team:**
- Verify fixes in staging
- Test edge cases
- Use manual testing tools

**Product Managers:**
- Review reports regularly
- Prioritize accessibility fixes
- Track compliance over time

### Documentation

**In Code:**
```html
<!-- Alt text explains the purpose, not just description -->
<img src="download-icon.png" alt="Download PDF report">

<!-- Not just: -->
<img src="download-icon.png" alt="Download icon">
```

**In Commits:**
```
fix: improve image alt text for accessibility

- Added descriptive alt text to product images
- Marked decorative images with alt=""
- WCAG 1.1.1 compliance achieved

Resolves: #123
```

---

## Part 9: Troubleshooting (5 minutes)

### Common Problems and Solutions

**Problem: "ANTHROPIC_API_KEY not found"**
```bash
# Solution: Check .env file
cat .env | grep ANTHROPIC_API_KEY

# Make sure the key is set
echo "ANTHROPIC_API_KEY=sk-ant-your-key-here" >> .env
```

**Problem: "ChromeDriver not found"**
```bash
# Solution: Install ChromeDriver
# Windows:
choco install chromedriver

# Mac:
brew install chromedriver

# Linux:
sudo apt install chromium-chromedriver
```

**Problem: "Timeout error"**
```bash
# Solution: Increase timeout in .env
BROWSER_TIMEOUT=60000
```

**Problem: "Connection refused"**
```bash
# Solution: Check if MCP server is accessible
python mcp_server/server.py

# In another terminal, test connection
python tests/test_agent_integration.py
```

**Problem: "Too many violations"**
```bash
# Solution: Start with critical issues first
> Check accessibility for https://mysite.com

# Focus on critical issues (🔴)
# Fix those first, then move to serious (🟠)
```

---

## Part 10: Next Steps

### What You've Learned

✅ Install and configure the system
✅ Run accessibility scans
✅ Interpret results
✅ Fix common issues
✅ Integrate into workflow

### Where to Go From Here

**1. Explore Documentation**
- [Tool Reference](TOOL_REFERENCE.md) - Detailed tool docs
- [Architecture](ARCHITECTURE.md) - How it works
- [Deployment](DEPLOYMENT.md) - Production setup

**2. Learn More About WCAG**
- [WCAG 2.2 Guidelines](https://www.w3.org/WAI/WCAG22/quickref/)
- [WebAIM Resources](https://webaim.org/)
- [A11y Project](https://www.a11yproject.com/)

**3. Practice**
- Scan your own projects
- Fix issues you find
- Share with your team

**4. Contribute**
- Report bugs
- Suggest features
- Share use cases

---

## Appendix: Quick Reference

### Common Commands

```bash
# Start agent
python run_agent.py

# Get help
> help

# List tools
> tools

# Comprehensive scan
> Check accessibility for [URL]

# Specific scans
> Check color contrast on [URL]
> Scan keyboard navigation for [URL]
> Test alt text for [URL]

# Different levels
> Check WCAG A for [URL]
> Check WCAG AA for [URL]
> Check WCAG AAA for [URL]

# Different formats
> Generate markdown report for [URL]
> Generate HTML report for [URL]

# Exit
> exit
```

### WCAG Quick Reference

| Level | Description | Use Case |
|-------|-------------|----------|
| A | Minimum | Legal baseline |
| AA | Standard | Most websites |
| AAA | Enhanced | Government, healthcare |

### Contrast Requirements

| Text Size | Level AA | Level AAA |
|-----------|----------|-----------|
| Normal | 4.5:1 | 7:1 |
| Large (18pt+) | 3:1 | 4.5:1 |

---

## Conclusion

You now have everything you need to start testing and improving accessibility! Remember:

1. **Start small** - Fix one issue at a time
2. **Test often** - Make it part of your workflow
3. **Learn continuously** - Accessibility is a journey
4. **Ask for help** - Community is here to support

**Happy testing! 🎉**

---

**Tutorial Version:** 1.0
**Last Updated:** October 1, 2025
