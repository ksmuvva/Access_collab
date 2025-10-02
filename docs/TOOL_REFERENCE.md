# MCP Tools Quick Reference

## Tool Overview

| Tool | WCAG Guidelines | Primary Focus | Output |
|------|----------------|---------------|--------|
| `scan_text_alternatives` | 1.1.1 | Alt text, labels, ARIA | JSON |
| `scan_keyboard_accessible` | 2.1.x, 2.4.7 | Keyboard navigation, focus | JSON |
| `scan_distinguishable` | 1.4.x | Color contrast, text size | JSON |
| `scan_navigable` | 2.4.x | Structure, headings, landmarks | JSON |
| `generate_accessibility_report` | All | Comprehensive report | JSON/MD/HTML |

---

## 1. scan_text_alternatives

### Purpose
Checks if all non-text content has appropriate text alternatives.

### WCAG Success Criteria
- **1.1.1** Non-text Content (Level A)

### What It Checks

| Element | Requirement | Rule ID |
|---------|-------------|---------|
| `<img>` | Must have `alt` attribute | `image-alt` |
| `<input type="image">` | Must have `alt` attribute | `input-image-alt` |
| `<area>` | Must have `alt` attribute | `area-alt` |
| `<button>` | Must have accessible name | `button-name` |
| `<a>` | Must have link text | `link-name` |
| `<label>` | Must be associated with input | `label` |
| `<object>`, `<embed>` | Must have text alternative | `object-alt` |

### Parameters
```json
{
  "url": "https://example.com",      // Required (or html_content)
  "html_content": "<html>...</html>",  // Optional alternative to url
  "level": "AA"                        // A, AA, or AAA (default: AA)
}
```

### Example Output
```json
{
  "tool": "scan_text_alternatives",
  "wcag_guideline": "1.1.1",
  "summary": {
    "total_violations": 3,
    "total_issues": 5,
    "critical_issues": 2,
    "passed_checks": 8
  },
  "violations": [
    {
      "rule_id": "image-alt",
      "description": "Images must have alternate text",
      "impact": "critical",
      "node_count": 2,
      "nodes": [...]
    }
  ],
  "recommendations": [
    "Add meaningful alt text to all images...",
    "Ensure all buttons have accessible names..."
  ]
}
```

---

## 2. scan_keyboard_accessible

### Purpose
Verifies all functionality is keyboard accessible.

### WCAG Success Criteria
- **2.1.1** Keyboard (Level A)
- **2.1.2** No Keyboard Trap (Level A)
- **2.4.3** Focus Order (Level A)
- **2.4.7** Focus Visible (Level AA)

### What It Checks

| Issue | Description | Rule ID |
|-------|-------------|---------|
| Keyboard traps | Elements that trap keyboard focus | `focus-order-semantics` |
| Tab index | Improper tabindex values | `tabindex` |
| Accesskeys | Conflicting access keys | `accesskeys` |
| Skip links | Missing bypass mechanisms | `bypass` |
| Hidden focus | Focusable elements with aria-hidden | `aria-hidden-focus` |

### Parameters
```json
{
  "url": "https://example.com",
  "level": "AA"
}
```

### Common Violations

**Positive tabindex (❌ Bad)**
```html
<div tabindex="1">...</div>  <!-- Don't use positive values -->
```

**Correct usage (✅ Good)**
```html
<button>Click Me</button>           <!-- Naturally focusable -->
<div tabindex="0" role="button">    <!-- Custom interactive element -->
<div tabindex="-1">                 <!-- Remove from tab order -->
```

---

## 3. scan_distinguishable

### Purpose
Checks visual presentation and color contrast.

### WCAG Success Criteria
- **1.4.1** Use of Color (Level A)
- **1.4.3** Contrast (Minimum) - 4.5:1 (Level AA)
- **1.4.4** Resize Text (Level AA)
- **1.4.6** Contrast (Enhanced) - 7:1 (Level AAA)
- **1.4.11** Non-text Contrast - 3:1 (Level AA)

### What It Checks

| Check | Requirement | Level |
|-------|-------------|-------|
| Text contrast | 4.5:1 normal, 3:1 large | AA |
| Text contrast | 7:1 normal, 4.5:1 large | AAA |
| UI component contrast | 3:1 minimum | AA |
| Links in text | Distinguishable without color | A |
| Text resizing | Can resize to 200% | AA |

### Parameters
```json
{
  "url": "https://example.com",
  "level": "AA"  // Use "AAA" for stricter contrast
}
```

### Contrast Requirements

| Text Size | Level AA | Level AAA |
|-----------|----------|-----------|
| Normal (<18pt) | 4.5:1 | 7:1 |
| Large (≥18pt or ≥14pt bold) | 3:1 | 4.5:1 |
| UI Components | 3:1 | 3:1 |

### Example Output (with contrast data)
```json
{
  "violations": [
    {
      "rule_id": "color-contrast",
      "nodes": [
        {
          "html": "<p class='text'>Hello</p>",
          "contrast_ratio": 2.8,
          "expected_ratio": 4.5,
          "foreground_color": "#888888",
          "background_color": "#ffffff"
        }
      ]
    }
  ]
}
```

---

## 4. scan_navigable

### Purpose
Validates page structure and navigation.

### WCAG Success Criteria
- **2.4.1** Bypass Blocks (Level A)
- **2.4.2** Page Titled (Level A)
- **2.4.3** Focus Order (Level A)
- **2.4.4** Link Purpose (Level A)
- **2.4.6** Headings and Labels (Level AA)

### What It Checks

| Element | Requirement | Rule ID |
|---------|-------------|---------|
| `<title>` | Must be present and descriptive | `document-title` |
| Headings | Proper hierarchy (h1→h2→h3) | `heading-order` |
| `<main>` | Exactly one per page | `landmark-one-main` |
| Landmarks | Unique and descriptive | `landmark-unique` |
| IDs | No duplicates | `duplicate-id` |
| Skip links | Present for navigation | `bypass` |

### Parameters
```json
{
  "url": "https://example.com",
  "level": "AA"
}
```

### Heading Hierarchy

**❌ Bad (skips levels)**
```html
<h1>Main Title</h1>
<h3>Section</h3>      <!-- Skipped h2! -->
<h2>Subsection</h2>   <!-- Out of order -->
```

**✅ Good**
```html
<h1>Main Title</h1>
<h2>Section</h2>
<h3>Subsection</h3>
<h3>Another Subsection</h3>
<h2>Next Section</h2>
```

### Landmark Structure

**✅ Recommended page structure**
```html
<header>
  <nav aria-label="Main navigation">...</nav>
</header>

<main>
  <h1>Page Title</h1>
  <article>...</article>
  <aside>...</aside>
</main>

<footer>...</footer>
```

---

## 5. generate_accessibility_report

### Purpose
Creates comprehensive accessibility report aggregating all scans.

### Parameters
```json
{
  "url": "https://example.com",                    // Required
  "scan_types": ["all"],                           // or specific: ["text_alternatives", "keyboard"]
  "level": "AA",                                   // A, AA, or AAA
  "format": "json"                                 // json, markdown, or html
}
```

### Scan Types

| Value | Description |
|-------|-------------|
| `"all"` | Run all 4 scans (default) |
| `"text_alternatives"` | Only text alternatives |
| `"keyboard"` | Only keyboard accessibility |
| `"distinguishable"` | Only color/contrast |
| `"navigable"` | Only structure/navigation |

### Output Formats

#### JSON (default)
Full programmatic access to all data

#### Markdown
```markdown
# Accessibility Report

## Summary
- Compliance Status: PARTIAL
- Compliance Score: 78.5%
- Total Violations: 12
...
```

#### HTML
Styled HTML report with color-coded sections

### Report Structure

```json
{
  "report_metadata": {
    "generated_at": "2025-10-01T12:00:00",
    "url": "https://example.com",
    "wcag_level": "AA",
    "scans_completed": 4
  },
  "summary": {
    "compliance_status": "PARTIAL",  // PASS, PARTIAL, or FAIL
    "compliance_score": 78.5,        // Percentage
    "total_violations": 12,
    "critical_issues": 3
  },
  "violations_by_category": {
    "text_alternatives": 3,
    "keyboard": 2,
    "distinguishable": 5,
    "navigable": 2
  },
  "top_violations": [...],           // Top 10 by impact
  "recommendations": [...],
  "detailed_results": {...}          // Full results from each scan
}
```

### Compliance Status

| Status | Criteria |
|--------|----------|
| **PASS** | No violations found |
| **PARTIAL** | Some violations, but no critical issues |
| **FAIL** | Has critical issues |

---

## Impact Levels

All tools return violations with impact levels:

| Impact | Description | Priority |
|--------|-------------|----------|
| **critical** | Blocks some users completely | Fix first |
| **serious** | Significant barrier | Fix soon |
| **moderate** | Noticeable issue | Fix eventually |
| **minor** | Small inconvenience | Low priority |

---

## Common Usage Patterns

### 1. Quick Scan
```python
from tools.text_alternatives import scan_text_alternatives

result = await scan_text_alternatives(
    url="https://example.com",
    level="AA"
)

if result['summary']['critical_issues'] > 0:
    print("⚠️  Critical issues found!")
```

### 2. Full Report
```python
from tools.report_generator import generate_accessibility_report

report = await generate_accessibility_report(
    url="https://example.com",
    scan_types=["all"],
    level="AA",
    format="markdown"
)

with open("report.md", "w") as f:
    f.write(report)
```

### 3. Targeted Scan
```python
# Only check color contrast
result = await scan_distinguishable(
    url="https://example.com",
    level="AAA"  # Strict contrast (7:1)
)
```

### 4. HTML Content
```python
html = """
<!DOCTYPE html>
<html lang="en">
<head><title>Test</title></head>
<body><img src="logo.png"></body>
</html>
"""

result = await scan_text_alternatives(
    html_content=html
)
```

---

## Error Handling

All tools return errors in a consistent format:

```json
{
  "error": "Browser failed to load URL",
  "details": "Connection timeout after 30s",
  "tool": "scan_text_alternatives"
}
```

Common errors:
- Invalid URL
- Network timeout
- Browser not available
- Invalid HTML content

---

## Performance Tips

1. **Use html_content for static pages** - Faster than loading URLs
2. **Limit scan types** - Only run needed scans
3. **Batch similar scans** - Group multiple URLs
4. **Adjust timeout** - Set BROWSER_TIMEOUT env var

---

## Best Practices

### 1. Progressive Testing
```
Level A → Level AA → Level AAA
```
Fix Level A issues before moving to AA.

### 2. Prioritize by Impact
```
Critical → Serious → Moderate → Minor
```

### 3. Manual Verification
Automated tools catch ~30-50% of issues. Always:
- Test with keyboard only
- Test with screen reader
- Test with zoom at 200%
- Check color blindness simulation

### 4. Regular Scanning
- Run on every deploy (CI/CD)
- Scan before major releases
- Monitor changes over time

---

## WCAG Quick Reference

### Perceivable (Principle 1)
- 1.1 Text Alternatives
- 1.2 Time-based Media
- 1.3 Adaptable
- 1.4 Distinguishable

### Operable (Principle 2)
- 2.1 Keyboard Accessible
- 2.2 Enough Time
- 2.3 Seizures and Physical Reactions
- 2.4 Navigable
- 2.5 Input Modalities

### Understandable (Principle 3)
- 3.1 Readable
- 3.2 Predictable
- 3.3 Input Assistance

### Robust (Principle 4)
- 4.1 Compatible

---

## Additional Resources

- [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/)
- [axe-core Rules](https://github.com/dequelabs/axe-core/blob/develop/doc/rule-descriptions.md)
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/)
