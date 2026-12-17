import csv
from datetime import datetime
import requests

HEADERS = {"User-Agent": "fleet-weather-alerts (github.com/your-username)"}
URL = "https://api.weather.gov/alerts/active"

SITES = [
    {"name": "Anchorage depot", "lat": 61.2181, "lon": -149.9003},
    {"name": "Fairbanks yard", "lat": 64.8378, "lon": -147.7164},
    {"name": "Juneau job site", "lat": 58.3019, "lon": -134.4197},
    {"name": "Utqiagvik station", "lat": 71.2906, "lon": -156.7886},
]

def get_alerts(lat, lon):
    params = {"point": f"{lat},{lon}"}
    response = requests.get(URL, params=params, headers=HEADERS, timeout=45)
    response.raise_for_status()
    return response.json()["features"]

SEVERITY_ORDER ={"Extreme": 0, "Severe": 1, "Moderate": 2, "Minor": 3, "Unknown": 4}

rows = []
for site in SITES:
        try:
             alerts = get_alerts(site["lat"], site["lon"])
        except requests.RequestException as error:
             print(f"{site['name']}: could not check alerts ({error})")
             continue
        for alert in alerts:
             p = alert["properties"]
             rows.append({
                  "site": site["name"],
                  "event": p["event"],
                  "severity": p["severity"],
                  "expires": p["expires"],
             })

        rows.sort(key=lambda row: SEVERITY_ORDER.get(row["severity"], 5))

        if not rows: 
            print("no active alerts at any site.")
        for row in rows:
            print(f"{row['severity']:<9} {row['site']}: {row['event']}")

filename = f"alerts_{datetime.now():%Y-%m-%d_%H%M}.CSV"
with open (filename, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["site", "event", "severity", "expires"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved {len(rows)} alerts to {filename}")      
