"""
Test that all 9 tools are being called in generate_accessibility_report
"""

import asyncio
import json
from mcp_server.tools.report_generator import generate_accessibility_report


async def test_all_tools():
    """Test that comprehensive report calls all 9 tools"""
    
    print("🧪 Testing comprehensive accessibility report with all 9 tools...")
    print("=" * 70)
    
    # Test URL
    test_url = "https://www.tpgarcdemo.com/about-as"
    
    try:
        # Generate comprehensive report (should use all tools)
        print(f"\n📍 Scanning URL: {test_url}")
        print("⏳ Running all scans (this may take 30-60 seconds)...\n")
        
        report_json = await generate_accessibility_report(
            url=test_url,
            scan_types=["all"],
            level="AA",
            format="json"
        )
        
        report = json.loads(report_json)
        
        # Check metadata
        print("✅ Report generated successfully!")
        print("\n📊 REPORT METADATA:")
        metadata = report.get("report_metadata", {})
        print(f"   Generated at: {metadata.get('generated_at')}")
        print(f"   URL: {metadata.get('url')}")
        print(f"   WCAG Level: {metadata.get('wcag_level')}")
        print(f"   Scans completed: {metadata.get('scans_completed')}")
        print(f"   Scans failed: {metadata.get('scans_failed')}")
        
        # Check which tools ran
        print("\n🔧 TOOLS EXECUTED:")
        detailed_results = report.get("detailed_results", {})
        
        expected_tools = [
            "text_alternatives",
            "keyboard",
            "distinguishable",
            "navigable",
            "wave",
            "lighthouse",
            "pa11y",
            "accessibility_insights"
        ]
        
        tools_ran = []
        tools_missing = []
        
        for tool in expected_tools:
            if tool in detailed_results:
                tools_ran.append(tool)
                tool_name = detailed_results[tool].get("tool", tool)
                print(f"   ✅ {tool_name}")
            else:
                tools_missing.append(tool)
                print(f"   ❌ {tool} - NOT FOUND")
        
        # Check errors
        errors = report.get("errors")
        if errors:
            print("\n⚠️  ERRORS ENCOUNTERED:")
            for tool, error in errors.items():
                print(f"   {tool}: {error}")
        
        # Summary
        print("\n" + "=" * 70)
        print(f"📈 SUMMARY:")
        print(f"   Total tools expected: {len(expected_tools)}")
        print(f"   Tools executed: {len(tools_ran)}")
        print(f"   Tools missing: {len(tools_missing)}")
        
        if len(tools_ran) == len(expected_tools):
            print("\n🎉 SUCCESS! All 9 tools are being called!")
            return True
        else:
            print(f"\n⚠️  WARNING: Only {len(tools_ran)}/{len(expected_tools)} tools executed")
            if tools_missing:
                print(f"   Missing tools: {', '.join(tools_missing)}")
            return False
            
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = asyncio.run(test_all_tools())
    exit(0 if success else 1)
