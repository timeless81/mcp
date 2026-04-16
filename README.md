# Weather Server MCP

## Overview
A simple weather service mcp with tools to query weather information for a given location.

## Setup
1. Write the weather_mcp.py which has the details about mcp server tools
2. It is based on fastAPI which is an HTML based interface supporting GET and POST web commands.

## Test API
1. Run the uvicorn at a chosen port (~/myenv/bin/uvicorn weather_mcp:app --port 8001 --reload).
2. Go to browser and open http://127.0.0.1:8001/. This will open the MCP server.
3. Try the http://127.0.0.1:8001/docs/ to use the prebuilt swagger UI interface to test the APIs.   
    a. Click "Try it now" and enter {"location": "San Jose"} in the JSON prompt and hit Execute.

