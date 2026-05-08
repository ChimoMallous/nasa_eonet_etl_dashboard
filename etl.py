import requests
import pandas as pd

# EONET api grab link
url = "https://eonet.gsfc.nasa.gov/api/v3/events/geojson?status=open" 

# Extract data from eonet api
def extract():
    request = requests.get(url)
    request.raise_for_status()
    response =  request.json()
    return response["features"]

# Transform data
def transform(data):
    transformed_data = []
    for event in data:
        geom = event.get("geometry")
        if geom and "coordinates" in geom:
            coords = geom["coordinates"]
            if isinstance(coords[0], list):
                lon, lat = coords[0][:2]
            else:
                lon, lat = coords
            transformed_data.append({
                "id": event["properties"].get("id", "N/A"),
                "title": event["properties"].get("title", "N/A"),
                "category": event["properties"].get("categories", "N/A")[0].get("title", "N/A"),
                "date": event["properties"].get("date", "N/A"),
                "lat": lat,
                "lon": lon
            })
    return transformed_data

# Load data
def load_data(transformed_data):
    try:
        df = pd.DataFrame(transformed_data)
        df['date'] = pd.to_datetime(df['date'], errors='coerce').dt.strftime('%B %d, %Y')
        return df
    except Exception as e:
        print(f"Failed to load data: {e}")
        return None    
    
