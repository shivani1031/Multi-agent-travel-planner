import os
import requests

from langchain_mcp_adapters.client import MultiServerMCPClient

from config import (
    AVIATION_STACK_API_KEY,
    OPENWEATHER_API_KEY,
    TAVILY_API_KEY,
)

# Create MCP Client (only Tavily for now)
client = MultiServerMCPClient(
    {
        "tavily": {
            "transport": "streamable_http",
            "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={TAVILY_API_KEY}"
        },

        # AviationStack MCP disabled due to Python version compatibility (requires 3.13+, system has 3.12.10)
        # and Windows security policies blocking UV virtual environment
        # "aviationstack": {
        #     "transport": "stdio",
        #     "command": r"E:\Multi_agent_system_with_MCP\aviationstack-mcp\.venv\Scripts\python.exe",
        #     "args": [
        #         "-m",
        #         "aviationstack_mcp",
        #         "mcp",
        #         "run"
        #     ],
        #     "env": {
        #         "AVIATION_STACK_API_KEY": AVIATION_STACK_API_KEY
        #     }
        # }   ,

        # Weather MCP disabled due to stdio transport issues - using direct API calls instead
        # "weather": {
        #     "transport": "stdio",
        #     "command": r"E:\travelling-agent\Multi_agent_system\langgraph_env3\Scripts\python.exe",
        #     "args": [
        #         r"E:\travelling-agent\Multi_agent_system\weather_mcp_server.py"
        #     ],
        #     "env": {
        #         "OPENWEATHER_API_KEY": OPENWEATHER_API_KEY
        #     }
        # }


    }
)


# Cache tools so we don't load them repeatedly
_tools_cache = None


async def get_tools():
    global _tools_cache

    if _tools_cache is None:
        try:
            _tools_cache = await client.get_tools()

        except Exception as e:
            print("\n========== FULL ERROR ==========")
            print(type(e))
            print(repr(e))

            if hasattr(e, "exceptions"):
                print("\nSUB EXCEPTIONS:")
                for i, sub in enumerate(e.exceptions):
                    print(f"\n--- Exception {i+1} ---")
                    print(type(sub))
                    print(repr(sub))

            raise

    return _tools_cache

async def call_tool(tool_name: str, args: dict = None):
    tools = await get_tools()

    tool = next(
        (tool for tool in tools if tool.name == tool_name),
        None,
    )

    if tool is None:
        raise ValueError(f"Tool '{tool_name}' not found")

    return await tool.ainvoke(args or {})


# ------------------------
# Tavily MCP Tools
# ------------------------



async def tavily_search(query: str):
    return await call_tool("tavily_search", {"query": query})


# AviationStack API direct calls (bypassing MCP due to compatibility issues)
async def list_airports(search: str = "", limit: int = 10):
    # Real-time AviationStack API call
    url = "http://api.aviationstack.com/v1/airports"
    params = {
        "access_key": AVIATION_STACK_API_KEY,
        "search": search,
        "limit": limit
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        if response.status_code != 200:
            print(f"AviationStack API Error: {data}")
            return {
                "data": [],
                "error": str(data)
            }

        return data
    except Exception as e:
        print(f"AviationStack API Exception: {e}")
        return {
            "data": [],
            "error": str(e)
        }


async def list_airlines(search: str = "", limit: int = 10):
    # Real-time AviationStack API call
    url = "http://api.aviationstack.com/v1/airlines"
    params = {
        "access_key": AVIATION_STACK_API_KEY,
        "search": search,
        "limit": limit
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        if response.status_code != 200:
            print(f"AviationStack API Error: {data}")
            return {
                "data": [],
                "error": str(data)
            }

        return data
    except Exception as e:
        print(f"AviationStack API Exception: {e}")
        return {
            "data": [],
            "error": str(e)
        }


# Direct OpenWeatherMap API calls (more reliable than MCP stdio transport)
async def current_weather(city: str):
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={
            "q": city,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric"
        }
    )

    data = response.json()

    if response.status_code != 200:
        return data

    return {
        "city": data["name"],
        "temperature_c": data["main"]["temp"],
        "feels_like_c": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"]
    }


async def forecast(city: str):
    url = "https://api.openweathermap.org/data/2.5/forecast"

    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    forecast = []

    # Return first 5 forecast entries
    for item in data["list"][:5]:
        forecast.append(
            {
                "datetime": item["dt_txt"],
                "temperature": item["main"]["temp"],
                "weather": item["weather"][0]["description"]
            }
        )

    return {
        "city": city,
        "forecast": forecast
    }
