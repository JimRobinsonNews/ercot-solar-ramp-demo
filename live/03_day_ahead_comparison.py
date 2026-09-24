"""
Pull ERCOT day-ahead hourly prices at LZ_WEST for the event day, to
compare against the real-time spike. Requires: pip install -r requirements.txt
"""
import os
import gridstatusio as gs
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

client = gs.GridStatusClient(api_key=os.environ["GRIDSTATUS_API_KEY"])

df = client.get_dataset(
    "ercot_spp_day_ahead_hourly",
    start="2026-04-24T20:00:00Z",
    end="2026-04-25T04:00:00Z",
    filter_column="location",
    filter_value="LZ_WEST",
)

df["interval_start_utc"] = pd.to_datetime(df["interval_start_utc"])
df["local"] = df["interval_start_utc"].dt.tz_convert("America/Chicago")

print(df[["local", "spp"]].to_string())
