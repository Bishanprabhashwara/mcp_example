#!/usr/bin/env python3
"""
Test script to verify MCP server tools are working correctly.
This will help identify if the issue is with the server or the client.
"""

import asyncio
import json
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from mcp_server import server, handle_list_tools, handle_call_tool

async def test_mcp_tools():
    """Test the MCP server tools."""
    print("Testing MCP Server Tools...")
    print("=" * 50)
    
    # Test 1: List available tools
    print("1. Testing tool listing...")
    try:
        tools_result = await handle_list_tools()
        print(f"✅ Found {len(tools_result.tools)} tools:")
        for tool in tools_result.tools:
            print(f"   - {tool.name}: {tool.description}")
        
        # Check if weather tools are present
        weather_tools = [tool.name for tool in tools_result.tools if 'weather' in tool.name.lower()]
        if weather_tools:
            print(f"✅ Weather tools found: {weather_tools}")
        else:
            print("❌ Weather tools not found!")
            
    except Exception as e:
        print(f"❌ Error listing tools: {e}")
    
    print("\n" + "=" * 50)
    
    # Test 2: Test weather tool call
    print("2. Testing weather tool call...")
    try:
        weather_args = {"city": "Colombo"}
        weather_result = await handle_call_tool("get_weather", weather_args)
        
        if weather_result and weather_result.content:
            print("✅ Weather tool call successful!")
            print("Response preview:")
            content_text = weather_result.content[0].text if weather_result.content else "No content"
            print(content_text[:200] + "..." if len(content_text) > 200 else content_text)
        else:
            print("❌ Weather tool call failed - no response")
            
    except Exception as e:
        print(f"❌ Error calling weather tool: {e}")
    
    print("\n" + "=" * 50)
    
    # Test 3: Test weather forecast tool call
    print("3. Testing weather forecast tool call...")
    try:
        forecast_args = {"city": "Colombo", "days": 3}
        forecast_result = await handle_call_tool("get_weather_forecast", forecast_args)
        
        if forecast_result and forecast_result.content:
            print("✅ Weather forecast tool call successful!")
            print("Response preview:")
            content_text = forecast_result.content[0].text if forecast_result.content else "No content"
            print(content_text[:200] + "..." if len(content_text) > 200 else content_text)
        else:
            print("❌ Weather forecast tool call failed - no response")
            
    except Exception as e:
        print(f"❌ Error calling weather forecast tool: {e}")

if __name__ == "__main__":
    asyncio.run(test_mcp_tools()) 