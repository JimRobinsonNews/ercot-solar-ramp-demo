"""
Sample-mode version of live/04_weather_check.py.

Uses a small, pre-saved excerpt of West Texas irradiance and cloud cover
(sample_data/west_tx_irradiance_event_window.csv) instead of calling the
Meteomatics API. No credentials required.

Data: Meteomatics (https://www.meteomatics.com/).
"""
import pandas as pd

df = pd.read_csv("../sample_data/west_tx_irradiance_event_window.csv", parse_dates=["local_time_ct"])
print(df.to_string(index=False))

print(f"\nCloud cover stayed at or near 0 octas throughout -- clear sky, routine sunset ramp.")
