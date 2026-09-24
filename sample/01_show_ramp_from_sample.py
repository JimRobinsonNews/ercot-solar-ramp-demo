"""
Sample-mode version of live/01_find_ramp_rt_price.py.

Uses a small, pre-saved excerpt of the April 24, 2026 event window
(sample_data/lz_west_rt_price_event_window.csv) instead of pulling 6 months
of live data from gridstatus.io. No API key required.

This CSV is a short illustrative excerpt for demonstration purposes, derived
from Grid Status data. Data provided by Grid Status (https://www.gridstatus.io/).
"""
import pandas as pd

df = pd.read_csv("../sample_data/lz_west_rt_price_event_window.csv", parse_dates=["local_time_ct"])
df["d_spp_15min"] = df["spp_usd_per_mwh"].diff()
df["d_spp_1hr"] = df["spp_usd_per_mwh"].diff(4)

print("LZ_WEST real-time price, April 24, 2026 event window:")
print(df.to_string(index=False))
print()
print(f"Peak 1-hour ramp: ${df['d_spp_1hr'].max():.2f}/MWh")
