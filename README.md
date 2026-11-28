# ERCOT Solar Ramp Event — April 24, 2026

A walkthrough of a real ERCOT price spike: LZ_WEST real-time settlement price
jumped from $320 to $1,130/MWh in one hour as statewide solar generation
collapsed at sunset — and the day-ahead market only priced that hour at $306.

This repo has the code used to find, confirm, and visualize the event.

## Structure

- **`live/`** — scripts that pull real, live data from gridstatus.io and
  Meteomatics. Require your own API credentials (see Setup below).
- **`sample/`** — the same analysis, but reading from the small CSVs in
  `sample_data/` instead of calling any API. **No credentials needed** — run
  these if you just want to see the analysis work.
- **`sample_data/`** — small, illustrative excerpts covering only the event
  window (a few hours on April 24, 2026), not a full data export.
- **`charts/`** — the two standalone HTML charts (open directly in a browser,
  no server needed):
  - `ercot_ramp_event.html` — LZ_WEST real-time vs. day-ahead price, and
    statewide solar output
  - `west_tx_irradiance.html` — West Texas solar irradiance and cloud cover

## Setup (for `live/` scripts)

```bash
pip install -r requirements.txt
cp .env.example .env
# edit .env with your own gridstatus.io API key and Meteomatics credentials
python live/01_find_ramp_rt_price.py
```

## Setup (for `sample/` scripts — no credentials needed)

```bash
pip install pandas
cd sample
python 01_show_ramp_from_sample.py
```

## Data sources & attribution

- **Grid Status** ([gridstatus.io](https://www.gridstatus.io/)) — ERCOT
  real-time price, day-ahead price, and fuel mix data. *Data provided by
  Grid Status.* The CSVs in `sample_data/` are small derived excerpts for
  illustration, not a redistribution of their compiled dataset — get your
  own API key at gridstatus.io to pull the full data yourself.
- **Meteomatics** ([meteomatics.com](https://www.meteomatics.com/)) — solar
  irradiance and cloud cover data.

This project is unaffiliated with, and not endorsed by, Grid Status Inc. or
Meteomatics AG. Data is provided "as is" by those services; see their
respective terms for accuracy and usage disclaimers.

## License

Code in this repo is MIT licensed (see `LICENSE`). This license covers the
scripts and charts only — it does not grant any rights to the underlying
Grid Status or Meteomatics data itself, which remains subject to those
providers' own terms.

---

## Contact Jim for upgraded weather

This project uses Meteomatics weather data. If you want upgraded, commercial-grade weather for your own product or operations, reach out to Jim directly: [Jim Robinson on the Meteomatics experts page](https://www.meteomatics.com/en/experts/jim-robinson/?utm_source=github&utm_medium=readme&utm_campaign=ercot-solar-ramp-demo&utm_content=contact-jim). On that page, click **Expert Call** to get in touch.
