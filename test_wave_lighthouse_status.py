"""
Test to check if WAVE and Lighthouse are actually running or in demo mode
"""
import asyncio
import json

async def check_tool_status():
    """Check if WAVE and Lighthouse are actually running"""
    
    print("🔍 Checking WAVE and Lighthouse status...")
    print("=" * 70)
    
    from mcp_server.tools.report_generator import generate_accessibility_report
    
    test_url = "https://www.tpgarcdemo.com/about-as"
    
    print(f"\n📍 Testing URL: {test_url}")
    print("🔄 Running scan...\n")
    
    report_json = await generate_accessibility_report(
        url=test_url,
        scan_types=["all"],
        level="AA",
        format="json"
    )
    
    report = json.loads(report_json)
    detailed = report.get("detailed_results", {})
    
    # Check WAVE
    print("📊 WAVE Scanner Status:")
    print("-" * 70)
    wave_data = detailed.get("wave", {})
    wave_mode = wave_data.get("mode", "unknown")
    wave_message = wave_data.get("message", "")
    wave_summary = wave_data.get("summary", {})
    
    print(f"   Mode: {wave_mode}")
    print(f"   Message: {wave_message}")
    print(f"   Summary: {wave_summary}")
    
    if wave_mode == "demo":
        print("\n   ❌ WAVE IS IN DEMO MODE - NOT ACTUALLY RUNNING!")
        print("   💡 To enable WAVE:")
        print("      1. Get free API key at https://wave.webaim.org/api/")
        print("      2. Set environment variable: WAVE_API_KEY=your_key")
    else:
        print("\n   ✅ WAVE is running in real mode")
    
    # Check Lighthouse
    print("\n📊 Lighthouse Scanner Status:")
    print("-" * 70)
    lighthouse_data = detailed.get("lighthouse", {})
    lighthouse_mode = lighthouse_data.get("mode", "unknown")
    lighthouse_message = lighthouse_data.get("message", "")
    lighthouse_summary = lighthouse_data.get("summary", {})
    
    print(f"   Mode: {lighthouse_mode}")
    print(f"   Message: {lighthouse_message}")
    print(f"   Summary: {lighthouse_summary}")
    
    if lighthouse_mode == "demo":
        print("\n   ❌ LIGHTHOUSE IS IN DEMO MODE - NOT ACTUALLY RUNNING!")
        print("   💡 To enable Lighthouse:")
        print("      1. Install Node.js from https://nodejs.org/")
        print("      2. Run: npm install -g lighthouse")
    else:
        print("\n   ✅ Lighthouse is running in real mode")
    
    # Summary
    print("\n" + "=" * 70)
    print("📋 SUMMARY:")
    
    tools_running = 0
    tools_demo = 0
    
    for tool_name in ["text_alternatives", "keyboard", "distinguishable", "navigable", 
                      "pa11y", "accessibility_insights", "wave", "lighthouse"]:
        tool_data = detailed.get(tool_name, {})
        mode = tool_data.get("mode", "real")
        
        if mode == "demo":
            print(f"   ⚠️  {tool_name:30s} DEMO MODE (not running)")
            tools_demo += 1
        else:
            summary = tool_data.get("summary", {})
            count = (
                summary.get("total_violations") or
                summary.get("violations") or
                summary.get("errors") or
                summary.get("total_issues") or
                0
            )
            print(f"   ✅ {tool_name:30s} RUNNING ({count} issues found)")
            tools_running += 1
    
    print("-" * 70)
    print(f"   Total tools running:     {tools_running}/8")
    print(f"   Total tools in demo mode: {tools_demo}/8")
    
    if tools_demo > 0:
        print("\n⚠️  WARNING: Some tools are in demo mode!")
        print("   Real scanning results are only from the running tools.")
        return 1
    else:
        print("\n✅ All tools are running in real mode!")
        return 0

if __name__ == "__main__":
    exit_code = asyncio.run(check_tool_status())
    exit(exit_code)
