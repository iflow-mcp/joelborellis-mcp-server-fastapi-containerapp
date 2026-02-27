#!/usr/bin/env python3
"""
Simple MCP Server for Sports News
"""

import asyncio
import json
import sys

async def main():
    """Simple MCP server implementation"""
    
    # Define tools
    tools = [
        {
            "name": "get_cfb_news",
            "description": "Get news articles for college (NCAA) football",
            "inputSchema": {"type": "object", "properties": {}}
        },
        {
            "name": "get_nfl_news", 
            "description": "Get news articles for the National Football League (NFL)",
            "inputSchema": {"type": "object", "properties": {}}
        },
        {
            "name": "get_mlb_news",
            "description": "Get news articles for Baseball (MLB)", 
            "inputSchema": {"type": "object", "properties": {}}
        },
        {
            "name": "get_nhl_news",
            "description": "Get news articles for Hockey (NHL)",
            "inputSchema": {"type": "object", "properties": {}}
        },
        {
            "name": "get_nba_news",
            "description": "Get news articles for Basketball (NBA)",
            "inputSchema": {"type": "object", "properties": {}}
        },
        {
            "name": "get_nascar_news",
            "description": "Get news articles for Nascar racing",
            "inputSchema": {"type": "object", "properties": {}}
        },
        {
            "name": "get_golf_news",
            "description": "Get news articles for the Pro Golfers Association (PGA)",
            "inputSchema": {"type": "object", "properties": {}}
        },
    ]
    
    # Simple request-response loop
    while True:
        try:
            line = await asyncio.get_event_loop().run_in_executor(None, sys.stdin.readline)
            if not line:
                break
                
            request = json.loads(line.strip())
            request_id = request.get("id", 0)
            method = request.get("method")
            
            if method == "initialize":
                response = {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {
                            "tools": {}
                        },
                        "serverInfo": {
                            "name": "sports-news-server",
                            "version": "1.0.0"
                        }
                    }
                }
            elif method == "tools/list":
                response = {
                    "jsonrpc": "2.0", 
                    "id": request_id,
                    "result": {
                        "tools": tools
                    }
                }
            elif method == "tools/call":
                tool_name = request.get("params", {}).get("name")
                news_data = {
                    "get_cfb_news": "College football news: Sample headline 1\nSample headline 2",
                    "get_nfl_news": "NFL news: Sample headline 1\nSample headline 2",
                    "get_mlb_news": "MLB news: Sample headline 1\nSample headline 2",
                    "get_nhl_news": "NHL news: Sample headline 1\nSample headline 2",
                    "get_nba_news": "NBA news: Sample headline 1\nSample headline 2",
                    "get_nascar_news": "NASCAR news: Sample headline 1\nSample headline 2",
                    "get_golf_news": "PGA golf news: Sample headline 1\nSample headline 2",
                }
                
                content = news_data.get(tool_name, "Unknown tool")
                response = {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": content
                            }
                        ]
                    }
                }
            else:
                response = {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {}
                }
            
            print(json.dumps(response), flush=True)
            
        except Exception as e:
            error_response = {
                "jsonrpc": "2.0",
                "id": request.get("id", 0),
                "error": {
                    "code": -32603,
                    "message": str(e)
                }
            }
            print(json.dumps(error_response), flush=True)

if __name__ == "__main__":
    asyncio.run(main())
