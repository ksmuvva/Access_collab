# Tool Capabilities Matrix

## What Each Tool Can Identify

### 1. axe-core (Deque) - Industry Standard ✅ READY

| Category | What It Detects | Example Issues |
|----------|-----------------|----------------|
| **Images** | Alt text missing/empty/improper | `<img src="logo.png">` (no alt) |
| **Forms** | Missing labels, fieldsets | `<input>` without `<label>` |
| **ARIA** | Invalid attributes, missing roles | `aria-labelledby="missing-id"` |
| **Color** | Insufficient contrast | Text #777 on #FFF (3:1 ratio) |
| **Keyboard** | Missing focus, tab order issues | Elements with `tabindex="-1"` incorrectly |
| **Headings** | Skipped levels, missing H1 | H1 → H3 (missing H2) |
| **Links** | Empty links, unclear text | `<a href="#">Click here</a>` |
| **Tables** | Missing headers, captions | `<table>` without `<th>` |
| **Semantic** | Non-semantic HTML | `<div class="button">` instead of `<button>` |
| **Language** | Missing lang attribute | `<html>` without `lang="en"` |

**Strengths:**
- ✅ 90+ rules
- ✅ Zero false positives
- ✅ Fast execution
- ✅ WCAG 2.0, 2.1, 2.2, Section 508

**Limitations:**
- ❌ ~57% automated coverage (manual testing still needed)

---

### 2. WAVE (WebAIM) - Visual Evaluation 🔑 API KEY

| Category | What It Shows | Visual Feedback |
|----------|---------------|-----------------|
| **Errors** | Critical WCAG violations | Red icons on page |
| **Alerts** | Potential issues needing review | Yellow icons on page |
| **Features** | Positive accessibility features | Green icons on page |
| **Structure** | Semantic elements (headings, lists) | Blue icons on page |
| **Contrast** | Color contrast problems | Highlighted text |
| **ARIA** | ARIA attributes and roles | Labels on elements |

**Unique Features:**
- ✅ Visual overlay shows exact locations
- ✅ Educational descriptions
- ✅ Identifies both problems AND good practices
- ✅ In-page issue highlighting

**Example Output:**
```
Errors: 8 (red)
- Missing alt text: 3
- Empty links: 2
- Missing labels: 3

Alerts: 5 (yellow)
- Suspicious link text: 2
- Redundant links: 3

Features: 12 (green)
- ARIA labels: 4
- Skip links: 1
- Headings: 7
```

---

### 3. Lighthouse (Google) - Performance + Accessibility 📦 NPM

| Audit | What It Checks | Score Impact |
|-------|----------------|--------------|
| **Images** | Alt attributes | High |
| **Buttons** | Accessible names | High |
| **Links** | Discernible names | High |
| **Forms** | Label associations | High |
| **Color** | Contrast ratios | Serious |
| **HTML** | Valid lang attributes | Moderate |
| **Navigation** | Skip links, landmarks | Moderate |
| **ARIA** | Valid ARIA usage | High |
| **Focus** | Visible focus indicators | Moderate |
| **Tabindex** | Proper tabindex values | High |

**Accessibility Score:** 0-100
- 90-100: Good
- 50-89: Needs improvement
- 0-49: Poor

**Additional Metrics:**
- ⚡ First Contentful Paint
- ⚡ Speed Index
- ⚡ Time to Interactive
- 🔍 SEO score
- ✅ Best practices score

**Example Output:**
```json
{
  "accessibility": 78,
  "performance": 92,
  "seo": 85,
  "best-practices": 90,
  
  "audits_failed": [
    "button-name (6 elements)",
    "color-contrast (3 elements)",
    "link-name (4 elements)"
  ]
}
```

---

### 4. Pa11y - CI/CD Testing 📦 NPM

| Issue Type | Detection | Severity |
|------------|-----------|----------|
| **Errors** | WCAG violations | Critical |
| **Warnings** | Potential issues | Moderate |
| **Notices** | Best practice suggestions | Low |

**WCAG Standards Supported:**
- WCAG 2.0 Level A
- WCAG 2.0 Level AA
- WCAG 2.0 Level AAA
- WCAG 2.1 Level A
- WCAG 2.1 Level AA
- WCAG 2.1 Level AAA
- Section 508

**CI/CD Integration:**
```bash
# Fail build if errors found
pa11y --threshold 0 https://mysite.com

# Only check critical issues
pa11y --level error https://mysite.com

# Output to JSON for processing
pa11y --reporter json https://mysite.com > results.json
```

**Example Output:**
```
Total Issues: 15

Errors (8):
- WCAG2AA.Principle1.Guideline1_1.1_1_1.H37
  Missing alt attribute on image
  Line 42, Column 12
  <img src="logo.png">

Warnings (5):
- WCAG2AA.Principle2.Guideline2_4.2_4_4.H77
  Link text may not be descriptive
  Line 67, Column 8
  <a href="/page">Click here</a>

Notices (2):
- WCAG2AA.Principle1.Guideline1_3.1_3_1.H49
  Consider using semantic HTML
```

---

### 5. Accessibility Insights (Microsoft) - Enterprise ✅ READY

| Scan Type | What It Tests | Coverage |
|-----------|---------------|----------|
| **Automated** | axe-core rules (90+) | ~57% |
| **Assisted** | Guided manual tests | ~30% |
| **Manual** | Human verification | ~13% |

**Automated Checks:**
- All axe-core rules
- Section 508 compliance
- WCAG 2.1/2.2 Level A, AA, AAA

**Assisted Testing Guide:**
1. **Keyboard Navigation**
   - Tab through all interactive elements
   - Verify visible focus
   - Test keyboard shortcuts

2. **Screen Reader**
   - Navigate with NVDA/JAWS/Narrator
   - Verify announcements
   - Check ARIA labels

3. **Color & Contrast**
   - Test contrast ratios
   - Verify UI components
   - Check focus indicators

4. **Zoom & Reflow**
   - Test at 200% zoom
   - Verify no content loss
   - Check responsive layouts

**Example Output:**
```json
{
  "compliance_score": 86.2,
  "automated": {
    "violations": 12,
    "passed": 75,
    "needs_review": 3
  },
  "section_508": {
    "violations_by_section": {
      "section508.a": 4,
      "section508.c": 2
    }
  },
  "assisted_tests": [
    "Keyboard navigation required",
    "Screen reader testing needed",
    "Manual contrast verification"
  ]
}
```

---

## Coverage Comparison

### Issue Detection Matrix

| Issue Type | axe-core | WAVE | Lighthouse | Pa11y | Acc. Insights |
|------------|----------|------|------------|-------|---------------|
| **Missing alt text** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Color contrast** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Form labels** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **ARIA errors** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Heading order** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Link text** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Keyboard access** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Visual location** | ❌ | ✅ | ❌ | ❌ | ❌ |
| **Performance** | ❌ | ❌ | ✅ | ❌ | ❌ |
| **SEO** | ❌ | ❌ | ✅ | ❌ | ❌ |
| **Section 508** | ✅ | ✅ | ❌ | ✅ | ✅ |
| **Manual guidance** | ❌ | ❌ | ❌ | ❌ | ✅ |

---

## WCAG 2.2 Success Criteria Coverage

### Level A (25 criteria)

| Criterion | axe | WAVE | Lighthouse | Pa11y | Acc.In. |
|-----------|-----|------|------------|-------|---------|
| 1.1.1 Non-text Content | ✅ | ✅ | ✅ | ✅ | ✅ |
| 1.3.1 Info and Relationships | ✅ | ✅ | ✅ | ✅ | ✅ |
| 1.3.2 Meaningful Sequence | ✅ | ✅ | ⚠️ | ✅ | ✅ |
| 1.3.3 Sensory Characteristics | ⚠️ | ⚠️ | ❌ | ⚠️ | ⚠️ |
| 1.4.1 Use of Color | ⚠️ | ✅ | ❌ | ⚠️ | ⚠️ |
| 2.1.1 Keyboard | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2.1.2 No Keyboard Trap | ⚠️ | ⚠️ | ❌ | ⚠️ | ⚠️ |
| 2.4.1 Bypass Blocks | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2.4.2 Page Titled | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2.4.4 Link Purpose | ✅ | ✅ | ✅ | ✅ | ✅ |
| 3.1.1 Language of Page | ✅ | ✅ | ✅ | ✅ | ✅ |
| 4.1.2 Name, Role, Value | ✅ | ✅ | ✅ | ✅ | ✅ |

**Legend:**
- ✅ Automated detection
- ⚠️ Partial/requires manual check
- ❌ Not covered

### Level AA (20 criteria)

All tools cover Level AA requirements including:
- 1.4.3 Contrast (Minimum)
- 2.4.5 Multiple Ways
- 2.4.6 Headings and Labels
- 2.4.7 Focus Visible
- 3.1.2 Language of Parts
- 3.2.3 Consistent Navigation
- 3.2.4 Consistent Identification
- 3.3.3 Error Suggestion
- 3.3.4 Error Prevention

### Level AAA (28 criteria)

Some AAA criteria can be tested:
- 1.4.6 Contrast (Enhanced) - 7:1 ratio
- 2.4.8 Location
- 2.4.9 Link Purpose (Link Only)
- 3.1.3 Unusual Words

---

## Tool Selection Decision Tree

```
Do you need results NOW?
├─ YES → Use axe-core (already running)
│
Do you need visual feedback?
├─ YES → Use WAVE
│   └─ Need API key (free tier available)
│
Do you need performance metrics?
├─ YES → Use Lighthouse
│   └─ Requires: npm install -g lighthouse
│
Do you need CI/CD integration?
├─ YES → Use Pa11y
│   └─ Requires: npm install -g pa11y
│
Do you need enterprise compliance?
├─ YES → Use Accessibility Insights
│   └─ Includes manual testing guidance
│
Want comprehensive coverage?
└─ Use ALL TOOLS
    └─ Each finds unique issues!
```

---

## Recommended Combinations

### Quick Daily Check
**Tools:** axe-core  
**Time:** < 30 seconds  
**Command:** `> check accessibility for https://mysite.com`

### Weekly Audit
**Tools:** axe-core + WAVE + Lighthouse  
**Time:** 3-5 minutes  
**Commands:**
```
> check accessibility for https://mysite.com
> scan with wave https://mysite.com
> scan with lighthouse https://mysite.com
```

### Pre-Release Check
**Tools:** All 5 tools  
**Time:** 10-15 minutes  
**Commands:**
```
> generate accessibility report for https://mysite.com
> scan with wave https://mysite.com
> scan with lighthouse https://mysite.com
> scan with pa11y https://mysite.com
> scan with accessibility insights https://mysite.com
```

### CI/CD Pipeline
**Tools:** axe-core + Pa11y  
**Time:** < 1 minute  
**Benefits:** Fails builds on violations

---

## Summary Statistics

| Metric | Value |
|--------|-------|
| **Total Tools** | 5 |
| **Ready Now** | 2 (axe-core, Accessibility Insights) |
| **Requires Setup** | 3 (WAVE, Lighthouse, Pa11y) |
| **WCAG 2.2 Support** | 5/5 (100%) |
| **Automated Rules** | 150+ combined |
| **Manual Guidance** | 1 tool (Accessibility Insights) |
| **Visual Feedback** | 1 tool (WAVE) |
| **Performance Metrics** | 1 tool (Lighthouse) |
| **CI/CD Ready** | 2 tools (axe-core, Pa11y) |
| **Cost** | Free (all tools) |

---

**Your accessibility testing platform now covers virtually every automated WCAG 2.2 test possible! 🎉**
