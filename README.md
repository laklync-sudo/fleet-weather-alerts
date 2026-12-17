# fleet-weather-alerts
Fleet Weather Alerts  A Python script that checks the National Weather Service (NWS) for active weather alerts at a list of fleet sites, ranks them by severity, and saves a CSV report.

## The problem

Companies with vehicles, crews, and job sites spread across a region need to know when severe weather threatens their people and equipment. Checking weather sites one location at a time is slow and easy to miss. This script checks every site at once and puts the most serious alerts at the top.

## What it does

- Checks each site in a list against the NWS active alerts API using its latitude and longitude
- Reports the alert type, severity, and expiration time for each site, or "no active alerts"
- Sorts results from most to least severe (Extreme, Severe, Moderate, Minor)
- Saves each run to a time-stamped CSV file that opens in Excel, Numbers, or Google Sheets
- Skips any site that fails (for example, a timeout) and keeps checking the rest

The sample sites are in Alaska because it often has active alerts for testing. They are examples, not a real company's locations.

## How to run it

Requires Python 3. No API key is needed.

    pip3 install requests
    python3 alerts.py

To check your own locations, edit the `SITES` list at the top of `alerts.py`.

## Example output

![Terminal output](output.png) 
![Terminal output](py_script_image1.png) 

## What I learned

- Calling a REST API with query parameters and a User-Agent header
- Reading nested JSON and pulling out the fields that matter
- Debugging real errors: a 400 Bad Request caused by an extra space in a parameter, and read timeouts from a slow API, which led me to add error handling
- Turning raw API data into a report someone could act on

## What I'd add next

- Send alerts to Slack or email
- Run automatically every hour
- Load sites from a CSV file a customer could supply
- Plot sites on a map colored by alert severity

## Data source

Alerts come from the [National Weather Service API](https://www.weather.gov/documentation/services-web-api), a free public service. Coverage is limited to the United States.
