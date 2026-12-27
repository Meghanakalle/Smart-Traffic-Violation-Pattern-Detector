import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import json
import requests
import folium
from folium.plugins import MarkerCluster
from datetime import datetime, time
import warnings
warnings.filterwarnings("ignore")



# alias time for some snippets that expect dtime
dtime = time

from streamlit_folium import folium_static

from datetime import datetime


def app(df):
    COLORS = ["#2927F7", "#50B8F6", "#7EDEFA", "#94FEFE", "#80FAD6"]

    @st.cache_data
    def load_demo_data():
        states = ['Punjab', 'Karnataka', 'Maharashtra','Gujarat','Uttar Pradesh','West Bengal','Delhi','Tamil Nadu',]
        return pd.DataFrame({
            'Date': pd.date_range('2023-01-01', periods=4000, freq='h'),
            'Violation_Type': np.random.choice(['Over-speeding','Signal Jumping', 'Drunk Driving', 'No Helmet'], 4000),
            'Fine_Amount': np.random.randint(500, 5000, 4000),
            'Registration_State': np.random.choice(states, 4000),
            'Location': np.random.choice(states, 4000),
            'lat': np.random.choice([31.1, 12.9, 19.7], 4000),
            'lon': np.random.choice([75.7, 77.6, 75.7], 4000)
        })

    # GEOJSON LOADER - Add this once
    @st.cache_data(ttl=3600)
    def load_geojsons():
