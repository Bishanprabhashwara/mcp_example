#!/usr/bin/env python3
"""
Debug script to test weather API calls through MCP server.
This will help identify if the issue is with the API calls or the client routing.
"""

import asyncio
import json
import sys
import os
import logging

# Set up detailed logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from mcp_server import handle_call_tool

async def debug_weather_mcp():
    """Debug weather API calls through MCP."""
    print("🔍 Debugging Weather MCP Calls...")
    print("=" * 60)
    
    # Test 1: Direct weather tool call with logging
    print("1. Testing direct weather tool call...")
    try:
        weather_args = {"city": "Colombo"}
        logger.info(f"Calling get_weather with args: {weather_args}")
        
        weather_result = await handle_call_tool("get_weather", weather_args)
        
        if weather_result and weather_result.content:
            print("✅ Weather tool call successful!")
            print("Full response:")
            content_text = weather_result.content[0].text if weather_result.content else "No content"
            print(content_text)
            
            # Check if it contains real weather data
            if "Temperature:" in content_text and "°C" in content_text:
                print("✅ Response contains real weather data!")
            else:
                print("❌ Response does not contain weather data!")
                
        else:
            print("❌ Weather tool call failed - no response")
            
    except Exception as e:
        print(f"❌ Error calling weather tool: {e}")
        logger.error(f"Exception details: {e}", exc_info=True)
    
    print("\n" + "=" * 60)
    
    # Test 2: Check if AI service is being called instead
    print("2. Testing if AI service is being called...")
    try:
        # Try calling a non-existent tool to see what happens
        fake_args = {"query": "test"}
        logger.info("Calling non-existent tool to test routing...")
        
        fake_result = await handle_call_tool("fake_tool", fake_args)
        
        if fake_result and fake_result.content:
            content_text = fake_result.content[0].text if fake_result.content else ""
            print(f"Response to fake tool: {content_text}")
            
            if "Unknown tool" in content_text:
                print("✅ Tool routing is working correctly")
            else:
                print("❌ Tool routing may be incorrect")
        else:
            print("❌ No response to fake tool call")
            
    except Exception as e:
        print(f"❌ Error with fake tool call: {e}")
    
    print("\n" + "=" * 60)
    
    # Test 3: Test weather forecast tool
    print("3. Testing weather forecast tool...")
    try:
        forecast_args = {"city": "Colombo", "days": 2}
        logger.info(f"Calling get_weather_forecast with args: {forecast_args}")
        
        forecast_result = await handle_call_tool("get_weather_forecast", forecast_args)
        
        if forecast_result and forecast_result.content:
            print("✅ Weather forecast tool call successful!")
            content_text = forecast_result.content[0].text if forecast_result.content else ""
            print("Response preview:")
            print(content_text[:300] + "..." if len(content_text) > 300 else content_text)
            
            # Check if it contains forecast data
            if "Forecast" in content_text and "Temperature" in content_text:
                print("✅ Response contains forecast data!")
            else:
                print("❌ Response does not contain forecast data!")
        else:
            print("❌ Weather forecast tool call failed")
            
    except Exception as e:
        print(f"❌ Error calling weather forecast tool: {e}")
        logger.error(f"Exception details: {e}", exc_info=True)

if __name__ == "__main__":
    asyncio.run(debug_weather_mcp()) 