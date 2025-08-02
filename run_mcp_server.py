#!/usr/bin/env python3
"""
MCP Server Runner

This script runs the MCP server that provides tools for exercise and recipe data.
The Flask chat application will connect to this server as a client.
"""

import asyncio
import sys
import os
from mcp_server import main

def run_mcp_server():
    """Run the MCP server."""
    print("🤖 Starting MCP Server...")
    print("📡 Server will provide tools for:")
    print("   - Exercise recommendations (via RapidAPI ExerciseDB)")
    print("   - Recipe recommendations (via Spoonacular API)")
    print("   - Workout plan generation (via Gemini AI)")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Goodbye! MCP server stopped.")
    except Exception as e:
        print(f"❌ Error starting MCP server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_mcp_server() 