# Accessibility Testing Platform - Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    WCAG 2.2 COMPLIANCE PLATFORM                         │
│                    Accessibility Testing Suite                           │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
            ┌───────▼──────┐               ┌───────▼──────┐
            │  CLI Agent   │               │  MCP Server  │
            │  (User I/O)  │◄─────────────►│  (9 Tools)   │
            └──────────────┘               └──────┬───────┘
                                                   │
        ┌──────────────────────────────────────────┼────────────────────────┐
        │                                          │                        │
        │                                          │                        │
┌───────▼────────┐  ┌──────────────┐  ┌──────────▼────────┐  ┌───────────▼──────┐
│  Core Tools    │  │  New Tools   │  │  External APIs    │  │  CLI Tools       │
│  (Built-in)    │  │  (Integrated)│  │  (Optional)       │  │  (Optional)      │
└───────┬────────┘  └──────┬───────┘  └──────────┬────────┘  └──────────┬───────┘
        │                  │                     │                      │
        │                  │                     │                      │
┌───────▼─────────────────▼─────────────────────▼──────────────────────▼────────┐
│                                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  axe-core    │  │  Acc.Insights│  │    WAVE      │  │  Lighthouse  │      │
│  │  ✅ Ready    │  │  ✅ Ready    │  │  🔑 API Key  │  │  📦 npm      │      │
│  │              │  │              │  │              │  │              │      │
│  │ • 90+ rules  │  │ • Automated  │  │ • Visual     │  │ • Score      │      │
│  │ • Fast       │  │ • Assisted   │  │ • Overlay    │  │ • 0-100      │      │
│  │ • Zero FP    │  │ • Manual     │  │ • Education  │  │ • Perf       │      │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                                                 │
│  ┌──────────────┐                                                              │
│  │    Pa11y     │                                                              │
│  │  📦 npm      │                                                              │
│  │              │                                                              │
│  │ • CI/CD      │                                                              │
│  │ • Threshold  │                                                              │
│  │ • WCAG 2.2   │                                                              │
│  └──────────────┘                                                              │
│                                                                                 │
│                        TESTING ENGINES                                          │
└─────────────────────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
            ┌───────▼──────┐               ┌───────▼──────┐
            │  Playwright  │               │   Browser    │
            │  (Chromium)  │               │   Context    │
            └──────────────┘               └──────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
            ┌───────▼──────┐               ┌───────▼──────┐
            │  Test Page   │               │  axe-core    │
            │  (URL/HTML)  │               │  (CDN Load)  │
            └──────────────┘               └──────────────┘
```

---

## Tool Flow Diagram

```
User Command
     │
     ▼
┌─────────────────────────────────────────────────────────┐
│  "check accessibility for https://example.com"          │
└─────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────┐
│  CLI Agent (Anthropic Claude)                           │
│  • Interpret natural language                           │
│  • Select appropriate tools                             │
│  • Format results                                       │
└─────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────┐
│  MCP Client (Tool Calls)                                │
│  • generate_accessibility_report                        │
│  • scan_text_alternatives                               │
│  • scan_with_wave (if enabled)                          │
└─────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────┐
│  MCP Server (Tool Execution)                            │
│  • Validate arguments                                   │
│  • Route to correct tool                                │
│  • Return JSON results                                  │
└─────────────────────────────────────────────────────────┘
     │
     ├─────────────┬─────────────┬─────────────┬──────────┐
     │             │             │             │          │
     ▼             ▼             ▼             ▼          ▼
┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐
│axe-core │  │  WAVE   │  │Lighthouse│  │ Pa11y   │  │Acc.Ins. │
│         │  │         │  │         │  │         │  │         │
│Browser  │  │HTTP API │  │CLI Exec │  │CLI Exec │  │Browser  │
│Context  │  │Request  │  │Process  │  │Process  │  │Context  │
└────┬────┘  └────┬────┘  └────┬────┘  └────┬────┘  └────┬────┘
     │            │            │            │            │
     └────────────┴────────────┴────────────┴────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  Aggregate      │
                    │  Results        │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  Format for     │
                    │  User Display   │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  Rich Console   │
                    │  Output         │
                    └─────────────────┘
```

---

## MCP Server Tool Registry

```
┌───────────────────────────────────────────────────────────────┐
│                    MCP SERVER TOOLS (9)                       │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│  SPECIALIZED SCANS (4)                                        │
│  ├─ scan_text_alternatives                                   │
│  │   └─ Tests: Alt text, ARIA labels, form labels           │
│  │                                                           │
│  ├─ scan_keyboard_accessible                                │
│  │   └─ Tests: Focus, tab order, keyboard traps             │
│  │                                                           │
│  ├─ scan_distinguishable                                    │
│  │   └─ Tests: Color contrast, text sizing                  │
│  │                                                           │
│  └─ scan_navigable                                          │
│      └─ Tests: Headings, links, landmarks                   │
│                                                               │
│  REPORT GENERATOR (1)                                         │
│  └─ generate_accessibility_report                            │
│      └─ Aggregates: All scans, formats output               │
│                                                               │
│  COMPREHENSIVE TOOLS (4) ⭐ NEW                               │
│  ├─ scan_with_wave                                           │
│  │   └─ Visual feedback, educational                        │
│  │                                                           │
│  ├─ scan_with_lighthouse                                    │
│  │   └─ Performance + accessibility audit                   │
│  │                                                           │
│  ├─ scan_with_pa11y                                         │
│  │   └─ CLI testing for CI/CD                               │
│  │                                                           │
│  └─ scan_with_accessibility_insights                        │
│      └─ Enterprise testing + manual guidance                │
│                                                               │
└───────────────────────────────────────────────────────────────┘
```

---

## Testing Coverage Map

```
┌─────────────────────────────────────────────────────────────────┐
│                      WCAG 2.2 PRINCIPLES                        │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
┌───────▼──────┐    ┌────────▼────────┐    ┌──────▼──────┐
│ PERCEIVABLE  │    │   OPERABLE      │    │UNDERSTANDABLE│
│  (1.x)       │    │    (2.x)        │    │   (3.x)      │
└───────┬──────┘    └────────┬────────┘    └──────┬───────┘
        │                    │                     │
        │                    │                     │
┌───────▼────────────────────▼─────────────────────▼───────┐
│                                                           │
│  1.1.1 Non-text Content           ✅✅✅✅✅              │
│  1.3.1 Info & Relationships       ✅✅✅✅✅              │
│  1.4.3 Contrast (Minimum)         ✅✅✅✅✅              │
│  2.1.1 Keyboard                   ✅✅✅✅✅              │
│  2.4.1 Bypass Blocks              ✅✅✅✅✅              │
│  2.4.2 Page Titled                ✅✅✅✅✅              │
│  2.4.4 Link Purpose               ✅✅✅✅✅              │
│  3.1.1 Language of Page           ✅✅✅✅✅              │
│  4.1.2 Name, Role, Value          ✅✅✅✅✅              │
│                                                           │
│  Legend: ✅ = Tool Coverage                               │
│  (All 5 tools cover these criteria)                      │
│                                                           │
└───────────────────────────────────────────────────────────┘
                              │
                    ┌─────────▼─────────┐
                    │    ROBUST (4.x)   │
                    │   ✅✅✅✅✅       │
                    └───────────────────┘
```

---

## Tool Selection Matrix

```
                              Speed
                                │
                        Fast    │    Slow
                                │
                    ┌───────────┼───────────┐
                    │           │           │
                    │  axe-core │           │
         Setup:     │  Pa11y    │Lighthouse │  
         None       │  Acc.Ins. │           │
                    │           │           │
                    ├───────────┼───────────┤
         Setup:     │           │           │
         Required   │   WAVE    │           │
                    │ (API Key) │           │
                    └───────────┴───────────┘

Use Case Selection:
┌────────────────────┬──────────────────────────┐
│  Quick Daily Scan  │  axe-core                │
├────────────────────┼──────────────────────────┤
│  Visual Feedback   │  WAVE                    │
├────────────────────┼──────────────────────────┤
│  Performance       │  Lighthouse              │
├────────────────────┼──────────────────────────┤
│  CI/CD Pipeline    │  Pa11y + axe-core        │
├────────────────────┼──────────────────────────┤
│  Enterprise Audit  │  Accessibility Insights  │
├────────────────────┼──────────────────────────┤
│  Comprehensive     │  All 5 Tools             │
└────────────────────┴──────────────────────────┘
```

---

## Data Flow Example

```
User: "check accessibility for https://google.com"
    │
    ▼
┌─────────────────────────────────────────────────┐
│ CLI Agent interprets natural language          │
│ → Identifies: URL scan request                 │
│ → Selects: generate_accessibility_report       │
└────────────────┬────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────┐
│ MCP Client calls tool with:                    │
│ {                                               │
│   "url": "https://google.com",                  │
│   "scan_types": ["all"],                        │
│   "level": "AA"                                 │
│ }                                               │
└────────────────┬────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────┐
│ MCP Server executes:                            │
│ • scan_text_alternatives()                      │
│ • scan_keyboard_accessible()                    │
│ • scan_distinguishable()                        │
│ • scan_navigable()                              │
│ (All use axe-core via Playwright)               │
└────────────────┬────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────┐
│ Browser Helper:                                 │
│ 1. Launch Playwright Chromium                   │
│ 2. Navigate to https://google.com               │
│ 3. Inject axe-core from CDN                     │
│ 4. Run axe.run() with specific tags             │
│ 5. Extract violations                           │
└────────────────┬────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────┐
│ Results Aggregation:                            │
│ {                                               │
│   "url": "https://google.com",                  │
│   "compliance_score": 95.3,                     │
│   "violations": 2,                              │
│   "wcag_level": "AA",                           │
│   "details": {...}                              │
│ }                                               │
└────────────────┬────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────┐
│ CLI Agent formats and displays:                 │
│                                                 │
│ ╔══════════════════════════════════════════╗   │
│ ║  Accessibility Report                    ║   │
│ ║  https://google.com                      ║   │
│ ╠══════════════════════════════════════════╣   │
│ ║  Score: 95.3 / 100                       ║   │
│ ║  Level: WCAG 2.2 AA                      ║   │
│ ║  Violations: 2                           ║   │
│ ║  Warnings: 0                             ║   │
│ ╚══════════════════════════════════════════╝   │
└─────────────────────────────────────────────────┘
```

---

## File Structure

```
accessibility-mcp-poc/
│
├── agent/                          # CLI Agent
│   ├── config.py                   # ✅ Updated: Tool config
│   ├── cli_agent.py               # Agent logic
│   └── mcp_client.py              # MCP communication
│
├── mcp_server/                     # MCP Server
│   ├── server.py                  # ✅ Updated: 9 tools
│   │
│   ├── tools/                      # Tool implementations
│   │   ├── text_alternatives.py   # Existing
│   │   ├── keyboard_accessible.py # Existing
│   │   ├── distinguishable.py     # Existing
│   │   ├── navigable.py           # Existing
│   │   ├── report_generator.py    # Existing
│   │   ├── wave_scanner.py        # ⭐ NEW
│   │   ├── lighthouse_scanner.py  # ⭐ NEW
│   │   ├── pa11y_scanner.py       # ⭐ NEW
│   │   ├── accessibility_insights.py # ⭐ NEW
│   │   └── tool_config.py         # ⭐ NEW
│   │
│   └── utils/
│       └── browser_helper.py      # Playwright integration
│
├── docs/
│   └── TOOLS_GUIDE.md             # ⭐ NEW (500+ lines)
│
├── test_tools_integration.py      # ⭐ NEW
├── TOOLS_INTEGRATION_README.md    # ⭐ NEW
├── TOOL_CAPABILITIES_MATRIX.md    # ⭐ NEW
├── NEW_TOOLS_INTEGRATION_SUMMARY.md # ⭐ NEW
├── FINAL_INTEGRATION_SUMMARY.md   # ⭐ NEW
└── ARCHITECTURE_DIAGRAM.md        # ⭐ NEW (This file)
```

---

## Component Dependencies

```
┌─────────────────────────────────────────────────┐
│            Python Dependencies                  │
├─────────────────────────────────────────────────┤
│  • anthropic (Claude AI)                        │
│  • playwright (Browser automation)              │
│  • aiohttp (HTTP requests for WAVE)             │
│  • asyncio (Async/await support)                │
│  • rich (Terminal formatting)                   │
│  • mcp (Model Context Protocol)                 │
└─────────────────────────────────────────────────┘
                      │
        ┌─────────────┴─────────────┐
        │                           │
┌───────▼──────────┐     ┌─────────▼──────────┐
│ Required         │     │ Optional            │
├──────────────────┤     ├─────────────────────┤
│ • Python 3.12+   │     │ • Node.js (LH/Pa11y)│
│ • Playwright     │     │ • WAVE API key      │
│ • Chromium       │     │ • npm packages      │
└──────────────────┘     └─────────────────────┘
```

---

**This architecture supports:**
- ✅ Modular tool integration
- ✅ Easy addition of new tools
- ✅ Flexible configuration
- ✅ Multiple testing strategies
- ✅ Comprehensive WCAG 2.2 coverage
