"""
Scan 6 months of ERCOT real-time settlement point prices at LZ_WEST
for the fastest daylight-hour price ramps (candidate solar ramp events).
Requires: pip install -r requirements.txt
"""
import os
import gridstatusio as gs
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

client = gs.GridStatusClient(api_key=os.environ["GRIDSTATUS_API_KEY"])

df = client.get_dataset(
    "ercot_spp_real_time_15_min",
    start="2026-03-24",
    end="2026-09-24",
    filter_column="location",
    filter_value="LZ_WEST",
)

df["interval_start_utc"] = pd.to_datetime(df["interval_start_utc"])
df["local"] = df["interval_start_utc"].dt.tz_convert("America/Chicago")
df["hour"] = df["local"].dt.hour
df = df.sort_values("interval_start_utc").reset_index(drop=True)

# Restrict to daylight hours (7am-8pm local) and compute ramp speed
daylight = df[(df["hour"] >= 7) & (df["hour"] <= 20)].copy()
daylight["d_spp_15min"] = daylight["spp"].diff()      # 15-min price change
daylight["d_spp_1hr"] = daylight["spp"].diff(4)        # 1-hour price change

print("Fastest 1-hour daylight ramps:")
print(daylight.nlargest(20, "d_spp_1hr")[["local", "spp", "d_spp_1hr"]])
