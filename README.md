# NASA EONET Natural Events ETL Dashboard

![Dashboard Screenshot](assets/nasa_eonet_dashboard.png)

## Overview
A lightweight ETL dashboard that extracts live natural disaster data from NASA's EONET API, processes it, and visualizes active global events on an interactive world map.

Built as a foundation project to develop real data engineering skills using a real-world NASA data source.

---

## What It Does

- **Extracts** live event data from NASA's [EONET API](https://eonet.gsfc.nasa.gov/) (wildfires, storms, volcanoes, floods and more)
- **Transforms** raw GeoJSON responses into structured, clean records
- **Loads** the data into a Pandas DataFrame ready for analysis
- **Visualizes** active events on an interactive world map with category filtering

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Requests | API extraction |
| Pandas | Data transformation |
| PyDeck | Interactive map visualization |
| Streamlit | Dashboard interface |

---

## Project Structure

```
nasa-eonet-etl-dashboard/
├── .streamlit/
│   └── config.toml
├── assets/
│   └── nasa_eonet_dashboard.png
├── etl.py           # ETL logic (extract, transform, load)
├── app.py           # Streamlit dashboard
└── requirements.txt
```

---

## Getting Started

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Run the dashboard:**
```bash
streamlit run app.py
```

No API key is needed — EONET is fully public.

---

## Features

- Live data pulled directly from NASA EONET on every run
- Handles both point and track-based event geometries
- Category filter to isolate specific disaster types
- Expandable dataframe view for raw event inspection
- One-click data refresh

---

## What I Learned

- Building a clean ETL pipeline with proper separation of concerns
- Parsing and handling inconsistent GeoJSON coordinate structures
- Defensive coding with `.get()` fallbacks on external API data
- Geospatial visualization with PyDeck and Streamlit

---

## Roadmap

- [ ] Add color coding by event category on the map
- [ ] Schedule pipeline runs with Apache Airflow
- [ ] Add Dockerized deployment
- [ ] Expand filtering by date range

---

## Data Source

[NASA EONET API v3](https://eonet.gsfc.nasa.gov/docs/v3) — Earth Observatory Natural Event Tracker, maintained by NASA's Earth Science Data Systems program.