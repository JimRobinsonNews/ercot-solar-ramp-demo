"""
Pull ERCOT statewide fuel mix (5-min actual generation) around the
identified price spike to confirm solar output was collapsing at the
same time. Requires: pip install -r requirements.txt
"""
import os
import gridstatusio as gs
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

client = gs.GridStatusClient(api_key=os.environ["GRIDSTATUS_API_KEY"])

df = client.get_dataset(
    "ercot_fuel_mix_instantaneous",
    start="2026-04-24T22:00:00Z",
    end="2026-04-25T02:00:00Z",
)

df["time_utc"] = pd.to_datetime(df["time_utc"])
df["local"] = df["time_utc"].dt.tz_convert("America/Chicago")

print(df[["local", "solar", "natural_gas", "power_storage"]].to_string())
