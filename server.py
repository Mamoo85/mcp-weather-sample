"""SAMPLE: small MCP server (stdio) over the free US National Weather Service API.

Three tools: get_forecast, get_alerts, find_stations. No API key needed.
Built as a labelled sample by Detroit Web Agent.
"""
import httpx
from mcp.server.fastmcp import FastMCP

BASE = "https://api.weather.gov"
HEADERS = {"User-Agent": "mcp-weather-sample (sample project)", "Accept": "application/geo+json"}

mcp = FastMCP("weather-sample")


def _get(path: str) -> dict:
    r = httpx.get(BASE + path, headers=HEADERS, timeout=20, follow_redirects=True)
    r.raise_for_status()
    return r.json()


@mcp.tool()
def get_forecast(latitude: float, longitude: float, periods: int = 4) -> str:
    """Forecast for a US location (latitude, longitude). Returns the next few periods."""
    try:
        pt = _get(f"/points/{latitude:.4f},{longitude:.4f}")
        fc = _get(pt["properties"]["forecast"].replace(BASE, ""))
    except Exception as e:  # network, 404 outside US, etc.
        return f"Could not get forecast: {e}"
    out = []
    for p in fc["properties"]["periods"][: max(1, min(periods, 14))]:
        out.append(f"{p['name']}: {p['temperature']}{p['temperatureUnit']}, "
                   f"wind {p['windSpeed']} {p['windDirection']}. {p['shortForecast']}")
    return "\n".join(out)


@mcp.tool()
def get_alerts(state: str) -> str:
    """Active weather alerts for a two-letter US state code, e.g. MI."""
    state = state.strip().upper()
    if len(state) != 2 or not state.isalpha():
        return "Give a two-letter US state code, e.g. MI."
    try:
        data = _get(f"/alerts/active?area={state}")
    except Exception as e:
        return f"Could not get alerts: {e}"
    feats = data.get("features", [])
    if not feats:
        return f"No active alerts for {state}."
    lines = [f"{len(feats)} active alert(s) for {state} (showing up to 5):"]
    for f in feats[:5]:
        p = f["properties"]
        lines.append(f"- {p['event']} ({p['severity']}): {p['headline']}")
    return "\n".join(lines)


@mcp.tool()
def find_stations(latitude: float, longitude: float, limit: int = 3) -> str:
    """Nearest observation stations to a US location."""
    try:
        pt = _get(f"/points/{latitude:.4f},{longitude:.4f}")
        st = _get(pt["properties"]["observationStations"].replace(BASE, ""))
    except Exception as e:
        return f"Could not find stations: {e}"
    rows = st.get("features", [])[: max(1, min(limit, 10))]
    return "\n".join(f"{r['properties']['stationIdentifier']}: {r['properties']['name']}" for r in rows) or "No stations found."


if __name__ == "__main__":
    mcp.run(transport="stdio")
