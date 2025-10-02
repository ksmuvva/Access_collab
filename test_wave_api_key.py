"""
Test WAVE API key configuration
"""
import asyncio
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

async def test_wave_with_api_key():
    """Test that WAVE scanner works with the configured API key"""
    
    print("🧪 Testing WAVE API Key Configuration")
    print("=" * 70)
    
    # Check environment variable
    wave_api_key = os.getenv("WAVE_API_KEY")
    print(f"\n📌 WAVE_API_KEY from environment: {wave_api_key}")
    
    if not wave_api_key:
        print("❌ WAVE_API_KEY not found in environment!")
        print("💡 Make sure to set it in .env file or environment")
        return 1
    
    print(f"✅ WAVE API Key configured: {wave_api_key[:8]}...")
    
    # Test the scanner
    print("\n🔄 Testing WAVE scanner with API key...")
    
    from mcp_server.tools.wave_scanner import scan_with_wave
    
    test_url = "https://www.example.com"
    print(f"📍 Test URL: {test_url}")
    
    try:
        result = await scan_with_wave(
            url=test_url,
            level="AA",
            api_key=wave_api_key
        )
        
        print("\n📊 WAVE Scan Result:")
        print("-" * 70)
        
        mode = result.get("mode", "real")
        message = result.get("message", "")
        summary = result.get("summary", {})
        
        print(f"   Mode: {mode}")
        if message:
            print(f"   Message: {message}")
        
        if mode == "demo":
            print("\n   ❌ WAVE is still in DEMO MODE!")
            print("   💡 The API key might be invalid or there was an error")
            if "error" in result:
                print(f"   Error: {result['error']}")
            return 1
        else:
            print("\n   ✅ WAVE IS RUNNING IN REAL MODE!")
            print(f"   Summary: {summary}")
            
            # Show some stats
            errors = summary.get("errors", 0)
            alerts = summary.get("alerts", 0)
            features = summary.get("features", 0)
            
            print(f"\n   📈 Results:")
            print(f"      Errors: {errors}")
            print(f"      Alerts: {alerts}")
            print(f"      Features: {features}")
            
            return 0
            
    except Exception as e:
        print(f"\n❌ Error testing WAVE scanner: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = asyncio.run(test_wave_with_api_key())
    
    if exit_code == 0:
        print("\n" + "=" * 70)
        print("🎉 SUCCESS! WAVE is configured and working!")
        print("   You now have 7 of 8 tools running!")
    else:
        print("\n" + "=" * 70)
        print("⚠️  WAVE API key test failed")
        print("   Check the error messages above")
    
    exit(exit_code)
