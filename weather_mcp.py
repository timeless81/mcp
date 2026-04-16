# %%
#%pip install fastapi
# %%

print("Starting MCP server...", flush=True)
from py_compile import main
import sys
import traceback
import logging

logging.basicConfig(
    filename='/tmp/mcp_server.log',
    level=logging.DEBUG,
    format='%(asctime)s %(levelname)s %(message)s'
)

try:
    # your existing server code here

    from fastapi import FastAPI
    import requests

    app = FastAPI() 

    TOOLS = [
        {
            "name": "get_weather",
            "description": "Get the current weather for a given location.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "location": {"type": "string", "description": "The location to get the weather for."}
                },
                "required": ["location"]
            }
        }
    ]

    def list_tools():
        return {"tools": TOOLS}

    @app.get("/")
    def root():
        return {"status": "server is running"}

    @app.get("/tools")
    def get_tools():
        return {"tools": TOOLS}

    @app.post("/tools/get_weather")
    def get_weather(input_data: dict):
        location = input_data.get("location")

        # using a free weather API to get the current weather for the given location
        url = f'https://wttr.in/{location}?format=j1'
        print(f"Fetching weather data from: {url}")
        response = requests.get(url).json()

        current = response['current_condition'][0]

        return {
            "location": location,
            "temperature_c": current['temp_C'],
            "temperature_f": current['temp_F'],
            "weather_desc": current['weatherDesc'][0]['value'],
            "humidity": current['humidity'],
            "wind_speed_kmph": current['windspeedKmph']
        }
       
        

except Exception as e:
    logging.error(traceback.format_exc())
    sys.stderr.write(traceback.format_exc())
    sys.exit(1)
    
print("MCP server started successfully.", flush=True)

# import sys
# import json

# for line in sys.stdin:
#     try:
#         req = json.loads(line)

#         if req["type"] == "list_tools":
#             print(json.dumps(list_tools()), flush=True)

#         elif req["type"] == "call_tool":
#             result = call_tool(req["name"], req["arguments"])
#             print(json.dumps(result), flush=True)

#     except Exception as e:
#         print(json.dumps({"error": str(e)}), flush=True)
    
     


