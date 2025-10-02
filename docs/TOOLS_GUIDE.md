# Accessibility Testing Tools - Complete Guide

This document provides comprehensive information about all accessibility testing tools integrated into the WCAG 2.2 Compliance Platform.

---

## 📊 Tool Overview

The platform now includes **5 industry-leading accessibility testing tools**, each serving different purposes:

| Tool | Type | Best For | Cost | Installation |
|------|------|----------|------|--------------|
| **axe-core** | Automated | Fast, accurate scanning | Free | None (CDN) |
| **WAVE** | Automated + Visual | Learning & visual feedback | Free tier | API key |
| **Lighthouse** | Audit | Performance + Accessibility | Free | npm install |
| **Pa11y** | CLI | CI/CD integration | Free | npm install |
| **Accessibility Insights** | Comprehensive | Enterprise compliance | Free | None |

---

## 🛠️ Tool Details

### 1. axe DevTools (Deque)

**Purpose:** Industry-standard accessibility testing engine

**What it does:**
- Runs 90+ accessibility rules
- Zero false positives
- Tests against WCAG 2.0, 2.1, 2.2, and Section 508
- Provides detailed violation data with code snippets
- Supports ARIA, color contrast, keyboard navigation

**Strengths:**
- ✅ Fast and accurate
- ✅ No installation required (loaded from CDN)
- ✅ Deep integration with browser
- ✅ Excellent WCAG guideline mapping
- ✅ Widely used in industry

**Limitations:**
- ❌ Cannot detect all issues (~57% automated coverage)
- ❌ Requires browser context

**Usage:**
```python
# Called automatically by existing tools
scan_text_alternatives(url="https://example.com")
scan_keyboard_accessible(url="https://example.com")
```

**WCAG Coverage:**
- ✅ Perceivable (1.x guidelines)
- ✅ Operable (2.x guidelines)
- ✅ Understandable (3.x guidelines)
- ✅ Robust (4.x guidelines)

---

### 2. WAVE (WebAIM)

**Purpose:** Visual accessibility evaluation with educational feedback

**What it does:**
- Visual representation of accessibility issues on page
- Categorizes findings into: Errors, Alerts, Features, Structural Elements
- Detailed contrast analysis
- Identifies positive accessibility features
- Educational descriptions for each issue

**Strengths:**
- ✅ Visual overlay shows exact issue locations
- ✅ Educational - great for learning
- ✅ Identifies both problems and good practices
- ✅ Color contrast analysis
- ✅ Free tier available

**Limitations:**
- ❌ Requires API key (free tier has rate limits)
- ❌ URL-only scanning (no HTML content)
- ❌ Rate limited on free tier

**Installation:**
1. Get free API key: https://wave.webaim.org/api/
2. Set environment variable: `WAVE_API_KEY=your_key_here`
3. Enable in config: `WAVE_ENABLED=true`

**Usage:**
```python
# With API key
result = await scan_with_wave(
    url="https://example.com",
    level="AA",
    api_key="your_api_key"
)

# Demo mode (without key)
result = await scan_with_wave(url="https://example.com")
```

**Output Format:**
```json
{
  "tool": "WAVE",
  "summary": {
    "errors": 5,
    "alerts": 3,
    "features": 10,
    "structural_elements": 15,
    "contrast_errors": 2
  },
  "wcag_compliance": {...},
  "recommendations": [...]
}
```

---

### 3. Lighthouse (Google)

**Purpose:** Comprehensive web quality auditing (performance + accessibility)

**What it does:**
- Accessibility score (0-100)
- Performance metrics (FCP, TTI, Speed Index)
- SEO analysis
- Best practices audits
- PWA compliance checking
- 40+ accessibility-specific audits

**Strengths:**
- ✅ Chrome DevTools integration
- ✅ Combines performance with accessibility
- ✅ Comprehensive scoring system
- ✅ Widely used by developers
- ✅ Continuous updates from Google

**Limitations:**
- ❌ Requires Node.js installation
- ❌ Slower than other tools
- ❌ Limited to Chrome/Chromium
- ❌ URL-only scanning

**Installation:**
```bash
# Requires Node.js
npm install -g lighthouse
```

Enable in environment:
```bash
LIGHTHOUSE_ENABLED=true
```

**Usage:**
```python
# Accessibility only
result = await scan_with_lighthouse(
    url="https://example.com",
    level="AA",
    categories=["accessibility"]
)

# Multiple categories
result = await scan_with_lighthouse(
    url="https://example.com",
    categories=["accessibility", "performance", "seo"]
)
```

**Output Format:**
```json
{
  "tool": "Lighthouse",
  "summary": {
    "score": 87,
    "total_audits": 42,
    "passed": 35,
    "failed": 7
  },
  "wcag_compliance": {...},
  "audits": [...],
  "performance": {
    "first_contentful_paint": "1.2s",
    "speed_index": "2.1s"
  }
}
```

---

### 4. Pa11y

**Purpose:** Command-line accessibility testing for CI/CD

**What it does:**
- Automated accessibility testing via CLI
- Uses HTML CodeSniffer rules
- Supports WCAG 2.0, 2.1, 2.2 standards
- Threshold-based testing
- JSON/CSV/HTML reporting
- Dashboard available (pa11y-dashboard)

**Strengths:**
- ✅ Perfect for CI/CD pipelines
- ✅ Command-line friendly
- ✅ Configurable thresholds
- ✅ Multiple output formats
- ✅ Can fail builds on violations

**Limitations:**
- ❌ Requires Node.js installation
- ❌ Command-line only (no GUI)
- ❌ URL-only scanning

**Installation:**
```bash
# Requires Node.js
npm install -g pa11y
```

Enable in environment:
```bash
PA11Y_ENABLED=true
```

**Usage:**
```python
# WCAG 2.2 AA scan
result = await scan_with_pa11y(
    url="https://example.com",
    level="AA"
)
```

**Output Format:**
```json
{
  "tool": "Pa11y",
  "standard": "WCAG22AA",
  "summary": {
    "total_issues": 12,
    "errors": 8,
    "warnings": 3,
    "notices": 1
  },
  "issues": {
    "critical": [...],
    "serious": [...],
    "moderate": [...],
    "minor": [...]
  },
  "recommendations": [...]
}
```

---

### 5. Accessibility Insights (Microsoft)

**Purpose:** Enterprise-grade accessibility testing suite

**What it does:**
- **Automated scanning** (powered by axe-core)
- **Assisted testing** with guided workflows
- **Manual testing** guidance
- Section 508 compliance
- Enterprise reporting
- Assessment workflows
- Compliance documentation

**Strengths:**
- ✅ Three testing modes (automated, assisted, manual)
- ✅ Enterprise-ready
- ✅ Section 508 compliance
- ✅ Guided manual testing workflows
- ✅ Comprehensive reporting
- ✅ No installation required
- ✅ Free and open source

**Limitations:**
- ❌ More complex than other tools
- ❌ Full coverage requires manual testing

**Usage:**
```python
# Automated scan
result = await scan_with_accessibility_insights(
    url="https://example.com",
    level="AA",
    scan_type="automated"
)

# With HTML content
result = await scan_with_accessibility_insights(
    html_content="<html>...</html>",
    scan_type="automated"
)
```

**Output Format:**
```json
{
  "tool": "Accessibility Insights",
  "powered_by": "axe-core",
  "scan_type": "automated",
  "summary": {
    "total_rules_tested": 90,
    "violations": 12,
    "passed_rules": 75,
    "needs_review": 3,
    "compliance_score": 86.21
  },
  "wcag_compliance": {...},
  "section_508": {...},
  "issues_by_severity": {...},
  "recommendations": [...],
  "assisted_testing_guide": {
    "manual_tests": [...]
  }
}
```

---

## 🎯 Tool Selection Guide

### Quick Scan (Fast Results)
**Use:** axe-core
- Fastest automated scanning
- Integrated into existing tools
- No setup required

### Comprehensive Audit
**Use:** WAVE + Lighthouse + Accessibility Insights
- Visual feedback (WAVE)
- Performance correlation (Lighthouse)
- Enterprise reporting (Accessibility Insights)

### CI/CD Integration
**Use:** axe-core + Pa11y
- Command-line friendly
- Fail builds on violations
- JSON output for processing

### Learning Accessibility
**Use:** WAVE + Accessibility Insights
- Visual feedback shows issues
- Educational descriptions
- Guided testing workflows

### Enterprise Compliance
**Use:** Accessibility Insights + WAVE
- Section 508 compliance
- Comprehensive documentation
- Manual testing guidance

---

## 📋 WCAG 2.2 Coverage Comparison

| Principle | axe-core | WAVE | Lighthouse | Pa11y | Acc. Insights |
|-----------|----------|------|------------|-------|---------------|
| **1. Perceivable** | ✅ | ✅ | ✅ | ✅ | ✅ |
| 1.1 Text Alternatives | ✅ | ✅ | ✅ | ✅ | ✅ |
| 1.3 Adaptable | ✅ | ✅ | ✅ | ✅ | ✅ |
| 1.4 Distinguishable | ✅ | ✅ | ✅ | ✅ | ✅ |
| **2. Operable** | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2.1 Keyboard | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2.4 Navigable | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2.5 Input Modalities | ✅ | ✅ | ❌ | ✅ | ✅ |
| **3. Understandable** | ✅ | ✅ | Partial | ✅ | ✅ |
| 3.1 Readable | ✅ | ✅ | ✅ | ✅ | ✅ |
| 3.2 Predictable | ✅ | ✅ | ❌ | ✅ | ✅ |
| **4. Robust** | ✅ | ✅ | ✅ | ✅ | ✅ |
| 4.1 Compatible | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 🚀 Quick Start

### 1. Core Tools (No Installation)
```bash
# Already working!
python run_agent_direct.py
> check accessibility for https://example.com
```

### 2. Enable WAVE (Optional)
```bash
# Get free API key
# Visit: https://wave.webaim.org/api/

# Set in .env
WAVE_ENABLED=true
WAVE_API_KEY=your_api_key_here

# Use in agent
> scan with wave https://example.com
```

### 3. Install Lighthouse (Optional)
```bash
# Install Node.js first, then:
npm install -g lighthouse

# Enable in .env
LIGHTHOUSE_ENABLED=true

# Use in agent
> scan with lighthouse https://example.com
```

### 4. Install Pa11y (Optional)
```bash
# Install Node.js first, then:
npm install -g pa11y

# Enable in .env
PA11Y_ENABLED=true

# Use in agent
> scan with pa11y https://example.com
```

---

## 📊 Recommended Testing Strategy

### Phase 1: Automated (Every Commit)
- **Tools:** axe-core
- **Purpose:** Catch obvious violations
- **Frequency:** Every commit/build
- **Time:** < 30 seconds

### Phase 2: Comprehensive (Weekly)
- **Tools:** WAVE, Lighthouse, Pa11y
- **Purpose:** Detailed analysis
- **Frequency:** Weekly or before releases
- **Time:** 2-5 minutes

### Phase 3: Assisted (Monthly)
- **Tools:** Accessibility Insights
- **Purpose:** Guided manual testing
- **Frequency:** Monthly or major features
- **Time:** 15-30 minutes

### Phase 4: Manual (Before Major Releases)
- **Tools:** Screen readers, keyboard testing
- **Purpose:** Real user validation
- **Frequency:** Before major releases
- **Time:** 1-2 hours

---

## 🔧 Configuration Reference

### Environment Variables

```bash
# Tool Enable/Disable
WAVE_ENABLED=false
LIGHTHOUSE_ENABLED=false
PA11Y_ENABLED=false

# API Keys
WAVE_API_KEY=

# Browser Settings
HEADLESS_BROWSER=true
BROWSER_TIMEOUT=30000

# Anthropic (required)
ANTHROPIC_API_KEY=your_key_here
```

### Tool Status Check

```python
from agent.config import config

# Check which tools are enabled
tools = config.tools_config
for tool_name, tool_info in tools.items():
    print(f"{tool_name}: {'✅' if tool_info['enabled'] else '❌'}")
```

---

## 📚 Additional Resources

### Official Documentation
- **axe-core:** https://github.com/dequelabs/axe-core
- **WAVE:** https://wave.webaim.org/
- **Lighthouse:** https://developers.google.com/web/tools/lighthouse
- **Pa11y:** https://pa11y.org/
- **Accessibility Insights:** https://accessibilityinsights.io/

### WCAG Guidelines
- **WCAG 2.2:** https://www.w3.org/WAI/WCAG22/quickref/
- **Understanding WCAG:** https://www.w3.org/WAI/WCAG22/Understanding/

### Learning Resources
- **WebAIM:** https://webaim.org/
- **MDN Accessibility:** https://developer.mozilla.org/en-US/docs/Web/Accessibility
- **Microsoft Accessibility:** https://www.microsoft.com/en-us/accessibility

---

## ✅ Summary

You now have **5 powerful accessibility testing tools** integrated into your WCAG 2.2 compliance platform:

1. ✅ **axe-core** - Fast automated scanning (already working)
2. ✅ **WAVE** - Visual feedback and learning (optional API key)
3. ✅ **Lighthouse** - Performance + accessibility (optional npm install)
4. ✅ **Pa11y** - CI/CD integration (optional npm install)
5. ✅ **Accessibility Insights** - Enterprise compliance (already working)

**All tools support WCAG 2.2 compliance testing!**
