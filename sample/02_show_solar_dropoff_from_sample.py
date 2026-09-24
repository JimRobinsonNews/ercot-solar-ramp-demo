"""
Sample-mode version of live/02_confirm_solar_dropoff.py.

Uses a small, pre-saved excerpt of ERCOT statewide fuel mix
(sample_data/ercot_solar_fuel_mix_event_window.csv). No API key required.

Data provided by Grid Status (https://www.gridstatus.io/).
"""
import pandas as pd

df = pd.read_csv("../sample_data/ercot_solar_fuel_mix_event_window.csv", parse_dates=["local_time_ct"])
print(df.to_string(index=False))

peak_solar = df["solar_mw"].max()
trough_solar = df["solar_mw"].min()
print(f"\nSolar output fell from {peak_solar:,.0f} MW to {trough_solar:,.0f} MW over this window.")
