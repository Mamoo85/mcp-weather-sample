"""Calls each tool once against the live NWS API."""
import server
print(server.get_forecast(42.33, -83.05, 2)); print()
print(server.get_alerts("MI")); print()
print(server.find_stations(42.33, -83.05, 2))
