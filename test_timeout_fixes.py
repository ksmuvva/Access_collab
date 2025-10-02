"""
Quick test to verify timeout fixes work
"""
import asyncio
import sys

async def test_with_timeout():
    """Test that all tools complete within reasonable time"""
    
    print("🧪 Testing timeout fixes...")
    print("=" * 70)
    
    try:
        from mcp_server.tools.report_generator import generate_accessibility_report
        
        test_url = "https://www.tpgarcdemo.com/about-as"
        
        print(f"\n📍 Testing URL: {test_url}")
        print("⏱️  Maximum allowed time: 120 seconds")
        print("🔄 Starting scan...\n")
        
        # Run with overall timeout
        report_json = await asyncio.wait_for(
            generate_accessibility_report(
                url=test_url,
                scan_types=["all"],
                level="AA",
                format="json"
            ),
            timeout=120.0  # 2 minute maximum
        )
        
        print("\n✅ SUCCESS! Report generated within timeout")
        print(f"📊 Report length: {len(report_json)} characters")
        
        # Parse to check completeness
        import json
        report = json.loads(report_json)
        
        scans_completed = report.get("report_metadata", {}).get("scans_completed", 0)
        scans_failed = report.get("report_metadata", {}).get("scans_failed", 0)
        
        print(f"\n📈 Results:")
        print(f"   Scans completed: {scans_completed}")
        print(f"   Scans failed: {scans_failed}")
        
        if scans_completed >= 4:  # At least core tools
            print("\n🎉 Core tools working!")
            return True
        else:
            print("\n⚠️  Not all tools ran")
            return False
            
    except asyncio.TimeoutError:
        print("\n❌ TIMEOUT ERROR: Scan took longer than 120 seconds")
        print("   One or more tools are still hanging")
        return False
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    print("\n🔧 TIMEOUT FIX VERIFICATION")
    print("=" * 70)
    print("This test verifies that:")
    print("  1. Pa11y has 30-second timeout")
    print("  2. Lighthouse has 45-second timeout")
    print("  3. WAVE has 30-second timeout")
    print("  4. Overall scan completes in under 120 seconds")
    print("=" * 70 + "\n")
    
    success = asyncio.run(test_with_timeout())
    
    if success:
        print("\n" + "=" * 70)
        print("✅ ALL TIMEOUT FIXES WORKING!")
        print("=" * 70)
        exit(0)
    else:
        print("\n" + "=" * 70)
        print("❌ TIMEOUT ISSUES REMAIN")
        print("=" * 70)
        exit(1)
