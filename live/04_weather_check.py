"""
Pull solar irradiance and cloud cover at three West Texas points to check
whether the ramp was a routine sunset decline or weather-driven.

Note: the event window is 18:45-19:45 CT (April 24), which in UTC (CDT = UTC-5)
is 23:45Z-00:45Z -- NOT 15:00Z-21:00Z (that range covers 10am-4pm CT, midday).

Credentials are read from a local .env file (never printed, never on camera).
Requires: pip install -r requirements.txt
"""
import io
import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()  # reads .env in this directory into environment variables

USER = os.environ["METEOMATICS_USERNAME"]
PASSWORD = os.environ["METEOMATICS_PASSWORD"]

MODEL = "mm-us1k"  # must be requested explicitly; unspecified falls back to coarser "mix"
PARAMETERS = "global_rad:W,direct_rad:W,effective_cloud_cover:octas,sunrise:sql,sunset:sql"
LOCATIONS = "31.8,-102.4+32.4,-101.8+32.9,-102.1"  # West Texas solar-region points

# Covers the actual price-spike window plus buffer: 6pm-9pm CT on April 24
TIME_RANGE = "2026-04-24T21:00:00Z--2026-04-25T02:00:00Z:PT15M"

url = (
    f"https://api.meteomatics.com/{TIME_RANGE}/"
    f"{PARAMETERS}/{LOCATIONS}/csv"
    f"?model={MODEL}"
)

response = requests.get(url, auth=(USER, PASSWORD))
response.raise_for_status()
df = pd.read_csv(io.StringIO(response.text), sep=";")

print(df.to_string())
