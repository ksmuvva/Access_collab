"""Test tools against a real page with known violations"""
import asyncio
import json
from mcp_server.tools.text_alternatives import scan_text_alternatives
from mcp_server.tools.distinguishable import scan_distinguishable

# HTML with DEFINITE accessibility violations
bad_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Test Page</title>
</head>
<body>
    <!-- VIOLATION: Image without alt text -->
    <img src="photo.jpg" width="200">
    
    <!-- VIOLATION: Poor color contrast -->
    <p style="color: #777; background: #999;">
        This text has poor contrast ratio
    </p>
    
    <!-- VIOLATION: Empty link -->
    <a href="/page"></a>
    
    <!-- VIOLATION: Form without label -->
    <form>
        <input type="text" name="email">
        <button>Submit</button>
    </form>
    
    <!-- VIOLATION: Empty button -->
    <button></button>
    
    <!-- VIOLATION: Missing heading hierarchy -->
    <h3>Subheading without H1 or H2</h3>
</body>
</html>
"""

async def test_raw_axe():
    """Test raw axe-core output"""
    print("="*70)
    print("TEST 1: Raw axe-core scan")
    print("="*70)
    
    from mcp_server.utils.browser_helper import scan_with_axe
    
    result = await scan_with_axe(html_content=bad_html, level="AA")
    
    print(f"\nTotal violations from axe: {len(result.get('violations', []))}")
    print(f"Total passes from axe: {len(result.get('passes', []))}")
    print(f"Total incomplete from axe: {len(result.get('incomplete', []))}")
    
    if result.get('violations'):
        print(f"\nViolations found by axe-core:")
        for v in result['violations']:
            nodes_count = len(v.get('nodes', []))
            print(f"  • {v['id']}: {v.get('help', 'N/A')} ({nodes_count} nodes)")
            print(f"    Impact: {v.get('impact', 'N/A')}")
    
    return result

async def test_text_alternatives():
    """Test text alternatives tool"""
    print("\n" + "="*70)
    print("TEST 2: Text Alternatives Tool")
    print("="*70)
    
    result = await scan_text_alternatives(html_content=bad_html, level="AA")
    
    print(f"\nViolations: {len(result.get('violations', []))}")
    print(f"Total issues: {result.get('total_issues', 0)}")
    print(f"Critical: {result.get('critical_issues', 0)}")
    
    if result.get('violations'):
        print(f"\nViolations found by tool:")
        for v in result['violations']:
            print(f"  • {v['id']}: {v.get('description', 'N/A')[:60]}")
    
    return result

async def test_distinguishable():
    """Test distinguishable (color contrast) tool"""
    print("\n" + "="*70)
    print("TEST 3: Distinguishable (Color Contrast) Tool")
    print("="*70)
    
    result = await scan_distinguishable(html_content=bad_html, level="AA")
    
    print(f"\nViolations: {len(result.get('violations', []))}")
    print(f"Total issues: {result.get('total_issues', 0)}")
    
    if result.get('violations'):
        print(f"\nViolations found:")
        for v in result['violations']:
            print(f"  • {v['id']}: {v.get('description', 'N/A')[:60]}")
    
    return result

async def main():
    print("\n" + "="*70)
    print("COMPREHENSIVE TOOL ASSESSMENT")
    print("Testing with HTML containing KNOWN violations")
    print("="*70 + "\n")
    
    # Test raw axe
    axe_result = await test_raw_axe()
    
    # Test individual tools
    text_result = await test_text_alternatives()
    contrast_result = await test_distinguishable()
    
    # Summary
    print("\n" + "="*70)
    print("FINAL ASSESSMENT")
    print("="*70)
    
    axe_violations = len(axe_result.get('violations', []))
    text_violations = len(text_result.get('violations', []))
    contrast_violations = len(contrast_result.get('violations', []))
    
    print(f"\nRaw axe-core violations: {axe_violations}")
    print(f"Text alternatives tool violations: {text_violations}")
    print(f"Color contrast tool violations: {contrast_violations}")
    
    if axe_violations > 0:
        print(f"\n✅ axe-core is detecting violations correctly")
        if text_violations == 0 and contrast_violations == 0:
            print(f"⚠️  BUT tools are filtering too aggressively!")
            print(f"   Tools need to show MORE violations from axe")
        else:
            print(f"✅ Tools are working correctly!")
    else:
        print(f"\n⚠️  axe-core found 0 violations - this might be a configuration issue")
    
    print(f"\n📊 Tool Quality: {'GOOD' if text_violations > 0 else 'NEEDS IMPROVEMENT'}")

if __name__ == "__main__":
    asyncio.run(main())
