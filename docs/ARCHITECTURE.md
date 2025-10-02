# Architecture Documentation

## System Architecture

### High-Level Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER                                     │
│              (Natural Language Prompts)                          │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ "Check accessibility for example.com"
                             │ "Scan this page for keyboard issues"
                             │ "Generate WCAG AA report"
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    CLI AGENT (Phase 3)                           │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │  • Natural Language Understanding                          │ │
│  │  • Intent Classification                                   │ │
│  │  • Prompt → Tool Routing                                   │ │
│  │  • Result Formatting & Display                             │ │
│  └────────────────────────────────────────────────────────────┘ │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ MCP Protocol (stdio transport)
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      MCP SERVER                                  │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                    Tool Router                             │ │
│  │         (server.py - call_tool function)                   │ │
│  └────────────────────────────────────────────────────────────┘ │
│                             │                                    │
│         ┌───────────────────┼───────────────────┐               │
│         │                   │                   │               │
│         ▼                   ▼                   ▼               │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐        │
│  │    Text     │    │  Keyboard   │    │Distinguish- │        │
│  │Alternatives │    │ Accessible  │    │    able     │        │
│  │   Tool      │    │    Tool     │    │    Tool     │        │
│  └─────────────┘    └─────────────┘    └─────────────┘        │
│         │                   │                   │               │
│         │                   ▼                   │               │
│         │            ┌─────────────┐            │               │
│         │            │  Navigable  │            │               │
│         │            │    Tool     │            │               │
│         │            └─────────────┘            │               │
│         │                   │                   │               │
│         └───────────────────┼───────────────────┘               │
│                             ▼                                    │
│                   ┌──────────────────┐                          │
│                   │     Report       │                          │
│                   │    Generator     │                          │
│                   └──────────────────┘                          │
│                             │                                    │
└─────────────────────────────┼────────────────────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  Browser Helper  │
                    │   (Selenium +    │
                    │    axe-core)     │
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  Chrome Browser  │
                    │   (Headless)     │
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │ Target Website   │
                    │  or HTML Content │
                    └──────────────────┘
```

---

## Component Details

### 1. CLI Agent (Phase 3 - Pending)

**Responsibilities:**
- Accept user prompts via command line
- Parse natural language intent
- Route to appropriate MCP tool
- Format and display results

**Technologies:**
- claude-agent-sdk-python
- anthropic-agents
- rich (terminal formatting)

**Example Interaction:**
```
$ python agent.py
> Check accessibility for https://example.com

🔍 Analyzing example.com...
✓ Running comprehensive scan...

📊 Results:
- Text Alternatives: 3 issues found
- Keyboard Access: All checks passed ✓
- Color Contrast: 2 violations detected
- Navigation: 1 warning

💡 Top Recommendation:
Add alt text to 3 images on the homepage.

> Generate full report in markdown

📄 Generating report...
✓ Saved to accessibility-report-2025-10-01.md
```

---

### 2. MCP Server (Phase 1 & 2 - Complete)

**File:** `mcp_server/server.py`

**Responsibilities:**
- Expose tools via MCP protocol
- Handle tool invocations
- Manage stdio transport
- Error handling and logging

**Key Functions:**

```python
@app.list_tools()
async def list_tools() -> list[Tool]:
    """Returns 5 available tools"""

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Routes tool calls to implementations"""
```

**Protocol:**
- **Transport:** stdio (standard input/output)
- **Format:** JSON-RPC messages
- **Connection:** Persistent, bidirectional

---

### 3. Accessibility Tools

#### A. Text Alternatives Tool
**File:** `mcp_server/tools/text_alternatives.py`

**Flow:**
```
Input (URL/HTML)
    → Browser loads content
    → axe-core scans with rules:
        - image-alt
        - button-name
        - label
        - link-name
    → Filter text alternative rules
    → Format violations
    → Generate recommendations
    → Return JSON result
```

**WCAG Coverage:** 1.1.1 (Level A)

---

#### B. Keyboard Accessible Tool
**File:** `mcp_server/tools/keyboard_accessible.py`

**Flow:**
```
Input (URL/HTML)
    → Browser loads content
    → axe-core scans with rules:
        - tabindex
        - focus-order-semantics
        - bypass
        - accesskeys
    → Filter keyboard rules
    → Identify violations
    → Generate recommendations
    → Return JSON result
```

**WCAG Coverage:** 2.1.1, 2.1.2, 2.4.3, 2.4.7

---

#### C. Distinguishable Tool
**File:** `mcp_server/tools/distinguishable.py`

**Flow:**
```
Input (URL/HTML)
    → Browser loads content
    → axe-core scans with rules:
        - color-contrast (AA: 4.5:1)
        - color-contrast-enhanced (AAA: 7:1)
        - link-in-text-block
        - meta-viewport
    → Extract contrast ratios
    → Identify violations + incomplete checks
    → Generate recommendations
    → Return JSON result with contrast data
```

**WCAG Coverage:** 1.4.1, 1.4.3, 1.4.4, 1.4.6, 1.4.11

**Special Feature:** Includes actual contrast ratios and color values

---

#### D. Navigable Tool
**File:** `mcp_server/tools/navigable.py`

**Flow:**
```
Input (URL/HTML)
    → Browser loads content
    → axe-core scans with rules:
        - document-title
        - heading-order
        - landmark-one-main
        - duplicate-id
        - bypass
    → Analyze page structure
    → Identify violations
    → Generate recommendations
    → Return JSON result
```

**WCAG Coverage:** 2.4.1, 2.4.2, 2.4.3, 2.4.4, 2.4.6

---

#### E. Report Generator Tool
**File:** `mcp_server/tools/report_generator.py`

**Flow:**
```
Input (URL + scan types + format)
    → Run selected scans in parallel:
        ├─ scan_text_alternatives()
        ├─ scan_keyboard_accessible()
        ├─ scan_distinguishable()
        └─ scan_navigable()
    → Aggregate results
    → Calculate compliance score
    → Prioritize violations by impact
    → Format output (JSON/Markdown/HTML)
    → Return formatted report
```

**Aggregation Logic:**
```python
compliance_score = (passed / (passed + violations)) * 100

compliance_status = {
    no violations: "PASS",
    no critical: "PARTIAL",
    has critical: "FAIL"
}
```

---

### 4. Utilities

#### A. WCAG Guidelines Database
**File:** `mcp_server/utils/wcag_guidelines.py`

**Structure:**
```python
@dataclass
class WCAGGuideline:
    id: str              # "1.1.1"
    level: str           # "A", "AA", "AAA"
    title: str           # "Non-text Content"
    description: str     # Full description
    principle: str       # Perceivable/Operable/etc.

WCAG_GUIDELINES = {
    "1.1.1": WCAGGuideline(...),
    "1.4.3": WCAGGuideline(...),
    # ... 25+ guidelines
}

AXE_RULE_TO_WCAG = {
    "image-alt": ["1.1.1"],
    "color-contrast": ["1.4.3"],
    # ... 30+ mappings
}
```

**Functions:**
- `get_guideline(id)` - Get specific guideline
- `get_guidelines_by_level(level)` - Filter by level
- `map_axe_rule_to_wcag(rule_id)` - Map axe rule to WCAG

---

#### B. Browser Helper
**File:** `mcp_server/utils/browser_helper.py`

**Class:** `BrowserHelper`

**Lifecycle:**
```python
with BrowserHelper(headless=True) as browser:
    # 1. Initialize Chrome WebDriver
    browser.start()

    # 2. Load content
    browser.load_url("https://example.com")
    # OR
    browser.load_html("<html>...</html>")

    # 3. Run axe-core
    results = browser.run_axe(
        options={
            "runOnly": {
                "type": "tag",
                "values": ["wcag2aa"]
            }
        }
    )

    # 4. Cleanup (automatic)
    browser.stop()
```

**Configuration:**
- Headless mode (via env var)
- Window size: 1920x1080
- Timeout: 30s (configurable)
- Chrome options: no-sandbox, disable-gpu

---

## Data Flow

### Scan Request Flow

```
1. User Input
   └─> "Check accessibility for example.com"

2. Agent Processing (Phase 3)
   ├─> Parse intent: "run comprehensive scan"
   ├─> Identify target: "example.com"
   └─> Select tool: "generate_accessibility_report"

3. MCP Call
   ├─> Tool: generate_accessibility_report
   ├─> Arguments: {url: "example.com", scan_types: ["all"], level: "AA"}
   └─> Transport: stdio JSON-RPC

4. MCP Server
   ├─> Receive call_tool request
   ├─> Route to report_generator.py
   └─> Execute async function

5. Report Generator
   ├─> Parallel execution:
   │   ├─> scan_text_alternatives()
   │   ├─> scan_keyboard_accessible()
   │   ├─> scan_distinguishable()
   │   └─> scan_navigable()
   │
   └─> Each scan:
       ├─> BrowserHelper.load_url()
       ├─> BrowserHelper.run_axe()
       ├─> Filter relevant rules
       ├─> Format violations
       └─> Generate recommendations

6. Aggregation
   ├─> Collect all scan results
   ├─> Calculate metrics
   ├─> Prioritize violations
   └─> Format report (JSON/MD/HTML)

7. Return to Agent
   └─> MCP response with formatted report

8. Agent Display
   ├─> Parse report data
   ├─> Format for terminal (rich library)
   └─> Display to user

9. User sees results
   └─> Actionable recommendations
```

---

## Error Handling

### Three-Level Error Strategy

#### 1. Tool Level
```python
try:
    results = await scan_with_axe(url=url)
except Exception as e:
    return {
        "error": str(e),
        "tool": "scan_text_alternatives"
    }
```

#### 2. Server Level
```python
try:
    result = await call_tool_function(name, arguments)
except Exception as e:
    logger.error(f"Tool {name} failed: {e}")
    return [TextContent(type="text", text=f"Error: {e}")]
```

#### 3. Report Level
```python
errors = {}
for scan_name, scan_func in scans.items():
    try:
        results[scan_name] = await scan_func()
    except Exception as e:
        errors[scan_name] = str(e)
        # Continue with other scans
```

**Strategy:** Graceful degradation - partial results better than total failure

---

## Performance Considerations

### Optimization Strategies

1. **Parallel Scans**
   ```python
   # All scans run concurrently
   await asyncio.gather(
       scan_text_alternatives(url),
       scan_keyboard_accessible(url),
       scan_distinguishable(url),
       scan_navigable(url)
   )
   ```

2. **Browser Reuse**
   ```python
   with BrowserHelper() as browser:
       # Multiple operations on same instance
       browser.load_url(url)
       results = browser.run_axe()
   ```

3. **Selective Scanning**
   ```python
   # Only run needed scans
   generate_report(
       url="...",
       scan_types=["text_alternatives", "keyboard"]
   )
   ```

### Benchmarks

| Operation | Time | Memory |
|-----------|------|--------|
| Browser startup | ~2s | 100MB |
| Page load | ~1-3s | +50MB |
| axe-core scan | ~2-5s | +50MB |
| Single tool | ~5-10s | 200MB |
| Full report | ~10-20s | 250MB |

---

## Security Considerations

### Current Safeguards

1. **No Code Execution**
   - Only scans HTML/CSS
   - No JavaScript eval()
   - Read-only operations

2. **Sandboxed Browser**
   - Headless Chrome
   - No file system access
   - Isolated process

3. **Input Validation**
   - URL validation
   - HTML sanitization via browser
   - Safe axe-core rules only

4. **Resource Limits**
   - Browser timeout (30s)
   - Memory limits (OS level)
   - Rate limiting (future)

---

## Extensibility

### Adding New Tools

```python
# 1. Create new tool file
# mcp_server/tools/new_tool.py

async def scan_new_feature(url, level="AA"):
    axe_results = await scan_with_axe(url, level)
    # Filter relevant rules
    # Format violations
    # Return results
    return {...}

# 2. Register in server.py

TOOLS.append(
    Tool(
        name="scan_new_feature",
        description="...",
        inputSchema={...}
    )
)

@app.call_tool()
async def call_tool(name, arguments):
    if name == "scan_new_feature":
        return await scan_new_feature(...)
```

### Adding New Output Formats

```python
# In report_generator.py

def _format_pdf(report_data):
    # Generate PDF
    return pdf_bytes

# Update format parameter
if format == "pdf":
    return _format_pdf(report_data)
```

---

## Testing Strategy

### Unit Tests
```python
# Test individual tools
await scan_text_alternatives(html_content=TEST_HTML)
assert result['summary']['total_violations'] > 0
```

### Integration Tests
```python
# Test MCP server
server = Server()
result = await server.call_tool("scan_text_alternatives", {...})
assert result is not None
```

### End-to-End Tests (Phase 4)
```python
# Test full workflow
agent.send_prompt("Check accessibility for test.html")
assert "violations" in agent.get_response()
```

---

## Deployment

### Local Development
```bash
# Install dependencies
pip install -r mcp_server/requirements.txt

# Start server
python mcp_server/run_server.py
```

### Production (Future)
- Docker container
- API gateway
- Load balancing
- Caching layer

---

## Monitoring & Logging

### Current Logging
```python
logger.info(f"Executing tool: {name}")
logger.error(f"Error: {str(e)}")
```

### Future Metrics
- Scan success rate
- Average scan time
- Tool usage statistics
- Error frequencies

---

## Future Architecture Enhancements

1. **Microservices**
   - Separate tool services
   - Message queue
   - Distributed scanning

2. **Caching**
   - Redis for results
   - TTL-based invalidation
   - Faster repeat scans

3. **Real-time Updates**
   - WebSocket for progress
   - Streaming results
   - Live updates

4. **Batch Processing**
   - Queue multiple URLs
   - Parallel browser instances
   - Result aggregation

---

**Architecture Version:** 1.0
**Last Updated:** October 1, 2025
**Status:** Phase 1 & 2 Complete
