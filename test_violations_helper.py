"""
Unit test for _get_violations_by_category helper function
"""
import sys
sys.path.insert(0, "C:\\Users\\ksmuv\\Downloads\\AI agnets Access\\accessibility-mcp-poc")

from mcp_server.tools.report_generator import _get_violations_by_category

def test_violations_by_category_helper():
    """Test that the helper function correctly extracts violation counts"""
    
    print("🧪 Testing _get_violations_by_category() helper function")
    print("=" * 70)
    
    # Mock results with different key naming conventions
    mock_results = {
        "text_alternatives": {
            "summary": {"total_violations": 5}
        },
        "keyboard": {
            "summary": {"total_violations": 2}
        },
        "pa11y": {
            "summary": {"errors": 12, "total_issues": 12}  # Uses "errors" key
        },
        "accessibility_insights": {
            "summary": {"violations": 4}  # Uses "violations" key
        },
        "wave": {
            "summary": {"errors": 0}  # Demo mode with 0
        },
        "lighthouse": {
            "summary": {}  # Empty summary
        }
    }
    
    print("\n📊 Mock data:")
    for scan_name, scan_data in mock_results.items():
        summary = scan_data.get("summary", {})
        print(f"   {scan_name:25s}: {summary}")
    
    # Test the helper function
    result = _get_violations_by_category(mock_results)
    
    print("\n✅ Result from _get_violations_by_category():")
    print("-" * 70)
    
    all_correct = True
    expected = {
        "text_alternatives": 5,
        "keyboard": 2,
        "pa11y": 12,
        "accessibility_insights": 4,
        "wave": 0,
        "lighthouse": 0
    }
    
    for scan_name, expected_count in expected.items():
        actual_count = result.get(scan_name, 0)
        status = "✅" if actual_count == expected_count else "❌"
        print(f"   {status} {scan_name:25s} Expected: {expected_count:3d}, Got: {actual_count:3d}")
        if actual_count != expected_count:
            all_correct = False
    
    print("-" * 70)
    
    if all_correct:
        print("\n🎉 SUCCESS! All violation counts are correct!")
        print("   The helper function properly handles different key names:")
        print("   • total_violations (core tools)")
        print("   • violations (Accessibility Insights)")
        print("   • errors (Pa11y, WAVE)")
        print("   • total_issues (Pa11y)")
        return 0
    else:
        print("\n❌ FAILED! Some counts don't match expected values")
        return 1

if __name__ == "__main__":
    exit_code = test_violations_by_category_helper()
    exit(exit_code)
