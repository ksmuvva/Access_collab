#!/usr/bin/env python3
"""
Debug test for the CLI agent prompt processing
"""

import sys
import os
import asyncio
import logging

# Add agent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'agent'))

from agent.cli_agent import AccessibilityAgent

# Set up detailed logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

async def debug_prompt_processing():
    """Debug the prompt processing step by step"""
    
    print("🔍 DEBUG: Testing Prompt Processing")
    print("=" * 50)
    
    # Test prompt
    test_prompt = "check accessiblity for www.google.com"
    print(f"Input: '{test_prompt}'")
    
    try:
        # Create agent
        print("\n1. Creating agent...")
        agent = AccessibilityAgent()
        
        # Initialize agent
        print("2. Initializing agent...")
        await agent.initialize()
        print("   ✅ Agent initialized")
        
        # Test interpretation
        print("3. Testing prompt interpretation...")
        interpretation = agent._interpret_prompt(test_prompt)
        print(f"   Tool: {interpretation['tool']}")
        print(f"   URL: {interpretation['arguments'].get('url', 'NOT FOUND')}")
        print(f"   Arguments: {interpretation['arguments']}")
        
        # Check if URL was found
        if 'url' not in interpretation['arguments']:
            print("   ❌ ERROR: No URL found in interpretation!")
            return
        
        print("   ✅ Interpretation successful")
        
        # Test MCP connection
        print("4. Testing MCP client...")
        if not agent.mcp_client:
            print("   ❌ ERROR: MCP client not initialized!")
            return
        
        if not agent.mcp_client.session:
            print("   ❌ ERROR: MCP session not connected!")
            return
        
        print("   ✅ MCP client connected")
        
        # List available tools
        print("5. Checking available tools...")
        tools = agent.mcp_client.get_available_tools()
        print(f"   Available tools: {[tool['name'] for tool in tools]}")
        
        if not tools:
            print("   ❌ ERROR: No tools available!")
            return
        
        # Check if target tool exists
        target_tool = interpretation['tool']
        tool_names = [tool['name'] for tool in tools]
        if target_tool not in tool_names:
            print(f"   ❌ ERROR: Tool '{target_tool}' not found in available tools!")
            print(f"   Available: {tool_names}")
            return
        
        print(f"   ✅ Target tool '{target_tool}' is available")
        
        # Test tool call
        print("6. Testing direct tool call...")
        tool_name = interpretation['tool']
        arguments = interpretation['arguments']
        
        print(f"   Calling: {tool_name}")
        print(f"   With args: {arguments}")
        
        try:
            result = await agent.mcp_client.call_tool(tool_name, arguments)
            print(f"   ✅ Tool call successful!")
            print(f"   Result type: {type(result)}")
            if isinstance(result, str):
                print(f"   Result preview: {result[:200]}...")
            else:
                print(f"   Result: {result}")
                
        except Exception as tool_error:
            print(f"   ❌ Tool call failed: {tool_error}")
            print(f"   Error type: {type(tool_error)}")
            import traceback
            traceback.print_exc()
            return
        
        # Test full process_prompt
        print("7. Testing full process_prompt...")
        try:
            response = await agent.process_prompt(test_prompt)
            print(f"   ✅ Full processing successful!")
            print(f"   Response preview: {response[:200]}...")
            
        except Exception as process_error:
            print(f"   ❌ Full processing failed: {process_error}")
            import traceback
            traceback.print_exc()
            
    except Exception as e:
        print(f"❌ DEBUG ERROR: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        try:
            await agent.shutdown()
        except:
            pass

if __name__ == "__main__":
    asyncio.run(debug_prompt_processing())