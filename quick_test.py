"""Quick tool validation"""
import asyncio
from mcp_server.tools.keyboard_accessible import scan_keyboard_accessible

async def quick_test():
    print("Testing tool with example.com...")
    result = await scan_keyboard_accessible(url='https://example.com', level='AA')
    
    print(f"\n✅ Tool: {result['tool']}")
    print(f"📊 Violations: {len(result['violations'])}")
    print(f"✅ Passed: {len(result['passed'])}")
    print(f"📋 Guidelines: {result['wcag_guidelines']}")
    
    if result['violations']:
        print(f"\n⚠️  Found {result['total_issues']} issues")
        print(f"🔴 Critical: {result['critical_issues']}")
    else:
        print("\n✅ No violations found!")
    
    return result

if __name__ == "__main__":
    asyncio.run(quick_test())
