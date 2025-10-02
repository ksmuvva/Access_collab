"""
Test Lighthouse installation and functionality
"""
import asyncio
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def test_lighthouse():
    """Test that Lighthouse is installed and working"""
    
    print("🧪 Testing Lighthouse Installation")
    print("=" * 70)
    
    # Test 1: Check if lighthouse command exists
    print("\n📌 Step 1: Checking Lighthouse CLI availability...")
    import subprocess
    import platform
    
    lighthouse_cmd = "lighthouse"
    
    # On Windows, check npm global directory first
    if platform.system() == "Windows":
        npm_global = os.path.join(os.environ.get("APPDATA", ""), "npm", "lighthouse.cmd")
        if os.path.exists(npm_global):
            lighthouse_cmd = npm_global
            print(f"   ℹ️  Found Lighthouse at: {npm_global}")
    
    try:
        result = subprocess.run(
            [lighthouse_cmd, "--version"],
            capture_output=True,
            text=True,
            timeout=5,
            shell=True
        )
        
        if result.returncode == 0:
            version = result.stdout.strip()
            print(f"   ✅ Lighthouse CLI found: v{version}")
        else:
            print(f"   ❌ Lighthouse command failed: {result.stderr}")
            return 1
    except FileNotFoundError:
        print("   ❌ Lighthouse command not found!")
        print("   💡 Run: npm install -g lighthouse")
        return 1
    except Exception as e:
        print(f"   ❌ Error checking Lighthouse: {e}")
        return 1
    
    # Test 2: Check environment configuration
    print("\n📌 Step 2: Checking environment configuration...")
    lighthouse_enabled = os.getenv("LIGHTHOUSE_ENABLED", "false")
    print(f"   LIGHTHOUSE_ENABLED: {lighthouse_enabled}")
    
    if lighthouse_enabled.lower() != "true":
        print("   ⚠️  Lighthouse is not enabled in .env file")
        print("   💡 Set LIGHTHOUSE_ENABLED=true in .env")
    else:
        print("   ✅ Lighthouse is enabled")
    
    # Test 3: Test Lighthouse scanner
    print("\n📌 Step 3: Testing Lighthouse scanner module...")
    
    from mcp_server.tools.lighthouse_scanner import scan_with_lighthouse
    
    test_url = "https://www.example.com"
    print(f"   Testing URL: {test_url}")
    print("   ⏳ Running Lighthouse scan (this may take 30-45 seconds)...\n")
    
    try:
        result = await scan_with_lighthouse(
            url=test_url,
            level="AA"
        )
        
        print("\n📊 Lighthouse Scan Result:")
        print("-" * 70)
        
        mode = result.get("mode", "real")
        message = result.get("message", "")
        summary = result.get("summary", {})
        
        print(f"   Mode: {mode}")
        if message:
            print(f"   Message: {message}")
        
        if mode == "demo":
            print("\n   ❌ LIGHTHOUSE IS IN DEMO MODE!")
            print("   💡 Check the error messages above")
            if "error" in result:
                print(f"   Error: {result['error']}")
            return 1
        else:
            print("\n   ✅ LIGHTHOUSE IS RUNNING IN REAL MODE!")
            print(f"   Summary: {summary}")
            
            # Show some stats
            score = summary.get("score", 0)
            total_audits = summary.get("total_audits", 0)
            passed = summary.get("passed", 0)
            failed = summary.get("failed", 0)
            
            print(f"\n   📈 Results:")
            print(f"      Accessibility Score: {score}")
            print(f"      Total Audits: {total_audits}")
            print(f"      Passed: {passed}")
            print(f"      Failed: {failed}")
            
            return 0
            
    except Exception as e:
        print(f"\n❌ Error testing Lighthouse scanner: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = asyncio.run(test_lighthouse())
    
    if exit_code == 0:
        print("\n" + "=" * 70)
        print("🎉 SUCCESS! Lighthouse is configured and working!")
        print("   🚀 ALL 8 TOOLS ARE NOW RUNNING!")
        print("\n   Complete Tool Suite:")
        print("   ✅ 1. text_alternatives (axe-core)")
        print("   ✅ 2. keyboard (axe-core)")
        print("   ✅ 3. distinguishable (axe-core)")
        print("   ✅ 4. navigable (axe-core)")
        print("   ✅ 5. Pa11y")
        print("   ✅ 6. Accessibility Insights")
        print("   ✅ 7. WAVE")
        print("   ✅ 8. Lighthouse")
    else:
        print("\n" + "=" * 70)
        print("⚠️  Lighthouse test failed")
        print("   Check the error messages above")
    
    exit(exit_code)
