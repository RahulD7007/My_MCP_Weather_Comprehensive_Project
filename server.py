
import requests
from mcp.server.fastmcp import FastMCP

# 1. Create MCP server
mcp = FastMCP("WeatherServer")


# 2. Create MCP tool
@mcp.tool()
def get_weather(city: str) -> dict:
    """Get current weather information for a city."""

    # Get city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_response = requests.get(
        geo_url,
        params={"name": city, "count": 1},
        timeout=15
    )

    geo_response.raise_for_status()
    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return {"error": "City not found"}

    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    # Get current weather
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_response = requests.get(
        weather_url,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m"
        },
        timeout=15
    )

    weather_response.raise_for_status()
    weather = weather_response.json()["current"]

    # Return weather information
    return {
        "city": location["name"],
        "country": location.get("country"),
        "temperature": weather["temperature_2m"],
        "humidity": weather["relative_humidity_2m"]
    }


# 3. Run MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")