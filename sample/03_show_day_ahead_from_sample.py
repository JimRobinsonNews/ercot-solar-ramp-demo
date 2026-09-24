"""
Sample-mode version of live/03_day_ahead_comparison.py.

Compares the day-ahead price excerpt against the real-time excerpt for the
same event window. No API key required.

Data provided by Grid Status (https://www.gridstatus.io/).
"""
import pandas as pd

rt = pd.read_csv("../sample_data/lz_west_rt_price_event_window.csv", parse_dates=["local_time_ct"])
da = pd.read_csv("../sample_data/lz_west_day_ahead_event_window.csv", parse_dates=["local_time_ct"])

rt_peak = rt.loc[rt["spp_usd_per_mwh"].idxmax()]
da_peak = da.loc[da["spp_usd_per_mwh"].idxmax()]

print("Day-ahead hourly prices:")
print(da.to_string(index=False))
print("\nReal-time 15-min prices:")
print(rt.to_string(index=False))

print(f"\nReal-time peak: ${rt_peak['spp_usd_per_mwh']:.2f}/MWh at {rt_peak['local_time_ct']}")
print(f"Day-ahead peak: ${da_peak['spp_usd_per_mwh']:.2f}/MWh at {da_peak['local_time_ct']}")
print(f"Gap: {rt_peak['spp_usd_per_mwh'] / da_peak['spp_usd_per_mwh']:.1f}x")
