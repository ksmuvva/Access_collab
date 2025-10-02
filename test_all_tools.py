"""
Comprehensive test of all MCP accessibility tools
"""
import asyncio
import json
from mcp_server.tools.text_alternatives import scan_text_alternatives
from mcp_server.tools.keyboard_accessible import scan_keyboard_accessible
from mcp_server.tools.distinguishable import scan_distinguishable
from mcp_server.tools.navigable import scan_navigable
from mcp_server.tools.report_generator import generate_accessibility_report


async def test_tool(tool_name, tool_func, **kwargs):
    """Test a single tool"""
    print(f"\n{'='*70}")
    print(f"Testing: {tool_name}")
    print(f"{'='*70}")
    
    try:
        result = await tool_func(**kwargs)
        print(f"✅ SUCCESS!")
        print(f"Tool: {result.get('tool', 'N/A')}")
        print(f"Violations: {len(result.get('violations', []))}")
        print(f"Passed: {len(result.get('passed', []))}")
        
        if result.get('violations'):
            print(f"\nFirst violation:")
            first = result['violations'][0]
            print(f"  - ID: {first.get('id')}")
            print(f"  - Impact: {first.get('impact')}")
            print(f"  - Description: {first.get('description', 'N/A')[:100]}...")
            
        return True
    except Exception as e:
        print(f"❌ FAILED: {type(e).__name__}: {str(e)}")
        return False


async def main():
    """Test all tools"""
    print("\n" + "="*70)
    print("COMPREHENSIVE TOOL ASSESSMENT")
    print("="*70)
    
    test_url = "https://www.example.com"
    results = {}
    
    # Test 1: Text Alternatives
    results['text_alternatives'] = await test_tool(
        "scan_text_alternatives",
        scan_text_alternatives,
        url=test_url,
        level="AA"
    )
    
    # Test 2: Keyboard Accessible
    results['keyboard'] = await test_tool(
        "scan_keyboard_accessible",
        scan_keyboard_accessible,
        url=test_url,
        level="AA"
    )
    
    # Test 3: Distinguishable
    results['distinguishable'] = await test_tool(
        "scan_distinguishable",
        scan_distinguishable,
        url=test_url,
        level="AA"
    )
    
    # Test 4: Navigable
    results['navigable'] = await test_tool(
        "scan_navigable",
        scan_navigable,
        url=test_url,
        level="AA"
    )
    
    # Test 5: Full Report
    results['report'] = await test_tool(
        "generate_accessibility_report",
        generate_accessibility_report,
        url=test_url,
        level="AA",
        scan_types=["all"],
        format="json"
    )
    
    # Summary
    print(f"\n{'='*70}")
    print("ASSESSMENT SUMMARY")
    print(f"{'='*70}")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for tool, success in results.items():
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{tool:30s} {status}")
    
    print(f"\n{passed}/{total} tools working correctly")
    
    if passed == total:
        print("\n🎉 ALL TOOLS ARE PERFECT! 🎉")
    else:
        print(f"\n⚠️  {total - passed} tool(s) need fixing")
    
    return passed == total


if __name__ == "__main__":
    success = asyncio.run(main())
    exit(0 if success else 1)
