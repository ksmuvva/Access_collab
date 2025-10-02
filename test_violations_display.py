"""
Test that violations_by_category shows correct counts
"""
import asyncio
import json

async def test_violations_display():
    """Test that all tool violations are counted correctly"""
    
    print("🧪 Testing violations_by_category display fix...")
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
    
    violations_by_category = report.get("violations_by_category", {})
    
    print("📊 VIOLATIONS BY CATEGORY:")
    print("-" * 70)
    
    total_shown = 0
    for category, count in violations_by_category.items():
        emoji = "✅" if count == 0 else "❌"
        print(f"   {emoji} {category:30s} {count:3d} violations")
        total_shown += count
    
    print("-" * 70)
    print(f"   Total violations shown: {total_shown}")
    
    # Check detailed results for actual counts
    print("\n🔍 ACTUAL RESULTS IN detailed_results:")
    print("-" * 70)
    
    detailed = report.get("detailed_results", {})
    actual_counts = {}
    
    for scan_name, scan_data in detailed.items():
        summary = scan_data.get("summary", {})
        
        # Get count from various possible keys
        count = (
            summary.get("total_violations") or
            summary.get("violations") or
            summary.get("errors") or
            summary.get("total_issues") or
            0
        )
        
        actual_counts[scan_name] = count
        
        if count > 0:
            print(f"   ✅ {scan_name:30s} {count:3d} issues found")
        else:
            mode = scan_data.get("mode", "")
            if mode == "demo":
                print(f"   ⚠️  {scan_name:30s} {count:3d} (demo mode)")
            else:
                print(f"   ✅ {scan_name:30s} {count:3d} (clean)")
    
    print("-" * 70)
    
    # Verify they match
    print("\n✅ VERIFICATION:")
    all_match = True
    for category in violations_by_category:
        shown = violations_by_category[category]
        actual = actual_counts.get(category, 0)
        
        if shown != actual:
            print(f"   ❌ {category}: shown={shown}, actual={actual} - MISMATCH!")
            all_match = False
        else:
            print(f"   ✅ {category}: {shown} (correct)")
    
    print("\n" + "=" * 70)
    if all_match:
        print("🎉 SUCCESS! All violation counts display correctly!")
        return True
    else:
        print("❌ FAILURE! Some counts are incorrect")
        return False


if __name__ == "__main__":
    success = asyncio.run(test_violations_display())
    exit(0 if success else 1)
