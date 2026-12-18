# MCP Weather Project

A simple **Model Context Protocol (MCP)** weather server and client built with Python, `FastMCP`, and `uv`. It exposes a weather lookup tool backed by the free [Open-Meteo](https://open-meteo.com/) Geocoding and Weather Forecast APIs (no API key required).

---

## Features

- **MCP Server (`server.py`)**: Runs over `stdio` transport using `FastMCP("WeatherServer")` and exposes the `get_weather` tool.
- **MCP Client (`client.py`)**: Connects to the MCP server via `stdio_client`, lists available tools, and invokes `get_weather`.
- **Live Weather & Geocoding**: Resolves city names to coordinates via Open-Meteo's Geocoding API and retrieves current temperature (`temperature_2m`) and relative humidity (`relative_humidity_2m`).

---

## Project Structure

```text
mcp-whether-project/
├── .python-version                  # Pins Python 3.11
├── client.py                        # Async MCP stdio client example (queries "Pune")
├── pyproject.toml                   # Project metadata and dependencies
├── README.md                        # Project documentation
├── server.py                        # FastMCP server exposing `get_weather`
├── uv.lock                          # Locked dependency versions for uv
└── src/
    └── mcp_whether_project/
        └── __init__.py              # Package entrypoint (`mcp-whether-project` script)
```

---

## Tech Stack & Dependencies

- **Python**: `>=3.11`
- **Package Manager / Build Backend**: [`uv`](https://docs.astral.sh/uv/) (`uv_build`)
- **Libraries**:
  - `mcp[cli]>=1.28,<2` — Model Context Protocol SDK (`FastMCP` server & `stdio` client)
  - `requests>=2.34.2` — HTTP client for Open-Meteo API requests
- **External APIs**:
  - Open-Meteo Geocoding API (`https://geocoding-api.open-meteo.com/v1/search`)
  - Open-Meteo Forecast API (`https://api.open-meteo.com/v1/forecast`)

---

## MCP Tool Reference

### `get_weather(city: str) -> dict`

Fetches the current temperature and relative humidity for a given city name.

**Parameters**
- `city` (`str`): Name of the city to look up (e.g., `"Pune"`).

**Example Output**
```json
{
  "city": "Pune",
  "country": "India",
  "temperature": 28.4,
  "humidity": 42
}
```

**Error Response**
```json
{
  "error": "City not found"
}
```

---

## Getting Started

### Prerequisites

- Python 3.11 or higher
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/) installed

### Installation

Clone the repository and install dependencies using `uv`:

```bash
git clone https://github.com/Sambodh2108/MCP-Whether-Project.git
cd MCP-Whether-Project
uv sync
```

---

## Usage

### Run the MCP Server

Start the `WeatherServer` directly over `stdio`:

```bash
uv run python server.py
```

### Run the MCP Client

`client.py` spawns the MCP server over `stdio`, lists registered tools, and calls `get_weather` for `"Pune"`:

```bash
uv run python client.py
```

> **Note:** `client.py` currently specifies local Windows paths for `uv.exe` and `--directory` inside `StdioServerParameters`. If you run it in a different environment, update `command` (e.g., `"uv"`) and the `--directory` path to match your local setup.
