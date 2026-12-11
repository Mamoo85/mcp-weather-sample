# mcp-weather-sample

**SAMPLE PROJECT.** A small Model Context Protocol (MCP) server in Python that
gives Claude Code three tools over the free US National Weather Service API.
It shows what a custom MCP server looks like: about 80 lines, one API, three
tools, no API key.

| Tool | What it does |
|---|---|
| `get_forecast(latitude, longitude, periods=4)` | Next forecast periods for a US location |
| `get_alerts(state)` | Active weather alerts for a two-letter state code |
| `find_stations(latitude, longitude, limit=3)` | Nearest observation stations |

## Install

```
pip install -r requirements.txt
```

## Connect to Claude Code

Put `.mcp.json` (included) in your project folder, or run:

```
claude mcp add weather-sample -- python /full/path/to/server.py
```

Then ask: "What is the forecast at 42.33, -83.05?" or "Any weather alerts in MI?"

## Test

Run `python test_server.py` (calls each tool once against the live API).
A saved Claude Code run that calls each tool is in `transcript.md`.

## Notes

- Data: api.weather.gov (US only, public, no key). Be polite; it is rate limited.
- Errors are returned as plain text so the model can explain them.
- MIT licensed. Made by Detroit Web Agent as a sample of custom MCP work.
