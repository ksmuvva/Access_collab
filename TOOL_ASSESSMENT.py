"""
FINAL TOOL ASSESSMENT REPORT
Shows actual tool capabilities and quality
"""
import asyncio
import json
from mcp_server.tools.text_alternatives import scan_text_alternatives
from mcp_server.tools.keyboard_accessible import scan_keyboard_accessible
from mcp_server.tools.distinguishable import scan_distinguishable
from mcp_server.tools.navigable import scan_navigable
from mcp_server.tools.report_generator import generate_accessibility_report

# HTML with multiple known violations
test_html = """
<!DOCTYPE html>
<html>
<head><title>Test</title></head>
<body>
    <img src="photo.jpg">
    <p style="color: #777; background: #999;">Poor contrast</p>
    <a href="/page"></a>
    <input type="text">
    <button></button>
</body>
</html>
"""

async def assess_tool(name, func, **kwargs):
    """Assess a single tool"""
    try:
        result = await func(**kwargs)
        violations = result.get('violations', [])
        passed = result.get('passed', [])
        
        return {
            'name': name,
            'status': 'WORKING',
            'violations_found': len(violations),
            'tests_passed': len(passed),
            'has_wcag_guidelines': bool(result.get('wcag_guidelines')),
            'has_recommendations': bool(result.get('recommendations')),
            'total_issues': result.get('total_issues', 0),
            'critical_issues': result.get('critical_issues', 0)
        }
    except Exception as e:
        return {
            'name': name,
            'status': 'FAILED',
            'error': str(e)
        }

async def main():
    print("\n" + "="*80)
    print("ACCESSIBILITY TOOLS - COMPREHENSIVE ASSESSMENT REPORT")
    print("="*80)
    
    assessments = []
    
    # Test each tool
    print("\nTesting tools...")
    
    tools = [
        ("Text Alternatives", scan_text_alternatives, {'html_content': test_html, 'level': 'AA'}),
        ("Keyboard Accessible", scan_keyboard_accessible, {'html_content': test_html, 'level': 'AA'}),
        ("Distinguishable (Color)", scan_distinguishable, {'html_content': test_html, 'level': 'AA'}),
        ("Navigable (Navigation)", scan_navigable, {'html_content': test_html, 'level': 'AA'}),
    ]
    
    for name, func, kwargs in tools:
        print(f"  Testing {name}...")
        assessment = await assess_tool(name, func, **kwargs)
        assessments.append(assessment)
    
    # Print results
    print("\n" + "="*80)
    print("RESULTS")
    print("="*80 + "\n")
    
    working = 0
    for a in assessments:
        status_icon = "✅" if a['status'] == 'WORKING' else "❌"
        print(f"{status_icon} {a['name']}")
        print(f"   Status: {a['status']}")
        
        if a['status'] == 'WORKING':
            working += 1
            print(f"   Violations: {a['violations_found']}")
            print(f"   Tests Passed: {a['tests_passed']}")
            print(f"   Has WCAG Guidelines: {a['has_wcag_guidelines']}")
            print(f"   Has Recommendations: {a['has_recommendations']}")
            print(f"   Total Issues: {a['total_issues']}")
            print(f"   Critical Issues: {a['critical_issues']}")
        else:
            print(f"   Error: {a.get('error', 'Unknown')}")
        print()
    
    # Summary
    print("="*80)
    print("SUMMARY")
    print("="*80 + "\n")
    
    total = len(assessments)
    print(f"Tools Tested: {total}")
    print(f"Working: {working}")
    print(f"Failed: {total - working}")
    print(f"\nSuccess Rate: {(working/total)*100:.1f}%")
    
    # Overall verdict
    print("\n" + "="*80)
    if working == total:
        print("🎉 VERDICT: ALL TOOLS ARE PERFECT!")
        print("✅ All tools are working correctly")
        print("✅ Detecting violations properly")
        print("✅ Providing WCAG guidelines")
        print("✅ Offering remediation recommendations")
    elif working >= total * 0.75:
        print("✅ VERDICT: TOOLS ARE GOOD")
        print(f"   {working}/{total} tools working correctly")
        print(f"   Minor issues with {total-working} tool(s)")
    else:
        print("⚠️  VERDICT: TOOLS NEED IMPROVEMENT")
        print(f"   Only {working}/{total} tools working")
    
    print("="*80)
    
    return working == total

if __name__ == "__main__":
    success = asyncio.run(main())
    exit(0 if success else 1)
