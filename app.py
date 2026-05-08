import streamlit as st
import pandas as pd
import pydeck as pdk
from etl import extract, transform, load_data

# Streamlit App Configuration
st.set_page_config(page_title="NASA EONET ETL Dashboard", layout="wide")
st.title("NASA EONET ETL Dashboard")

# ETL Process
data = extract()
transformed_data = transform(data) 
df = load_data(transformed_data)

# Display Data Map and Filter
if not df.empty:

    # Category Filter
    category = st.selectbox("Filter by Event Category", ["All"] + df["category"].dropna().unique().tolist())
    if category != "All":
        df = df[df["category"] == category]
    
    # Display Active Event Count
    st.write(f"{len(df)} Active Events")

    # Map Visualization
    layer = pdk.Layer(
        "ScatterplotLayer",
        data=df,
        get_position="[lon, lat]",
        get_radius=50000,
        get_fill_color=[255, 0, 0],
        pickable=True
    )
    map = pdk.Deck(
        layers=[layer],
        initial_view_state=pdk.ViewState(latitude=0, longitude=0, zoom=1),
        tooltip={"text": "{id}\n{title}\n{category}\n{date}"}
    )
    st.pydeck_chart(map)

    # DataFrame Display
    with st.expander("View Active DataFrame"):
        st.dataframe(pd.concat([df.head(10), df.tail(10)]))

# Refresh Button
if st.button("Refresh Data"):
    st.rerun()