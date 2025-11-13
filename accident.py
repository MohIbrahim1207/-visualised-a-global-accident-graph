# Import necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from folium.plugins import HeatMap
from datetime import datetime
import plotly.express as px

# Set style for visualizations
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 8)

# Load dataset (replace with your actual data source)
# Sample data loading - adjust according to your actual data format
try:
    # Try reading CSV first
    accidents = pd.read_csv('traffic_accidents.csv')
except FileNotFoundError:
    # Sample data creation if file not found (for demonstration)
    data = {
        'datetime': pd.date_range(start='2024-01-01', periods=500, freq='H'),
        'latitude': np.random.uniform(37.7, 37.8, 500),
        'longitude': np.random.uniform(-122.5, -122.4, 500),
        'weather': np.random.choice(['Clear', 'Rain', 'Fog', 'Snow'], 500),
        'road_condition': np.random.choice(['Dry', 'Wet', 'Icy', 'Flooded'], 500),
        'severity': np.random.randint(1, 5, 500),
        'road_type': np.random.choice(['Highway', 'Residential', 'Downtown', 'Rural'], 500)
    }
    accidents = pd.DataFrame(data)
    accidents['hour'] = accidents['datetime'].dt.hour
    accidents['day_of_week'] = accidents['datetime'].dt.day_name()

# Data Exploration
print("Dataset Info:")
print(accidents.info())
print("\nFirst 5 rows:")
print(accidents.head())

# Basic Statistics
print("\nBasic Statistics:")
print(accidents.describe(include='all'))

## 1. Time Analysis
# Accidents by hour of day
plt.figure(figsize=(12, 6))
sns.countplot(x='hour', data=accidents, palette='viridis')
plt.title('Accidents by Hour of Day')
plt.xlabel('Hour of Day')
plt.ylabel('Number of Accidents')
plt.savefig('accidents_by_hour.png')
plt.show()

# Accidents by day of week
plt.figure(figsize=(12, 6))
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
sns.countplot(x='day_of_week', data=accidents, order=day_order, palette='magma')
plt.title('Accidents by Day of Week')
plt.xlabel('Day of Week')
plt.ylabel('Number of Accidents')
plt.xticks(rotation=45)
plt.savefig('accidents_by_day.png')
plt.show()

## 2. Weather Conditions Analysis
plt.figure(figsize=(12, 6))
sns.countplot(x='weather', data=accidents, palette='coolwarm')
plt.title('Accidents by Weather Condition')
plt.xlabel('Weather Condition')
plt.ylabel('Number of Accidents')
plt.savefig('accidents_by_weather.png')
plt.show()

# Weather vs. Severity
plt.figure(figsize=(12, 6))
sns.boxplot(x='weather', y='severity', data=accidents, palette='coolwarm')
plt.title('Accident Severity by Weather Condition')
plt.xlabel('Weather Condition')
plt.ylabel('Severity Level')
plt.savefig('severity_by_weather.png')
plt.show()

## 3. Road Conditions Analysis
plt.figure(figsize=(12, 6))
sns.countplot(x='road_condition', data=accidents, palette='Blues')
plt.title('Accidents by Road Condition')
plt.xlabel('Road Condition')
plt.ylabel('Number of Accidents')
plt.savefig('accidents_by_road_condition.png')
plt.show()

# Road type analysis
plt.figure(figsize=(12, 6))
sns.countplot(x='road_type', data=accidents, palette='Greens')
plt.title('Accidents by Road Type')
plt.xlabel('Road Type')
plt.ylabel('Number of Accidents')
plt.savefig('accidents_by_road_type.png')
plt.show()

## 4. Combined Factors Analysis
# Weather and Road Condition
plt.figure(figsize=(14, 8))
sns.countplot(x='weather', hue='road_condition', data=accidents, palette='viridis')
plt.title('Accidents by Weather and Road Condition')
plt.xlabel('Weather Condition')
plt.ylabel('Number of Accidents')
plt.legend(title='Road Condition')
plt.savefig('accidents_weather_road_combined.png')
plt.show()

# Time and Weather
plt.figure(figsize=(14, 8))
sns.countplot(x='hour', hue='weather', data=accidents, palette='coolwarm')
plt.title('Accidents by Hour and Weather Condition')
plt.xlabel('Hour of Day')
plt.ylabel('Number of Accidents')
plt.legend(title='Weather Condition')
plt.savefig('accidents_hour_weather_combined.png')
plt.show()

## 5. Hotspot Analysis (Geospatial Visualization)
# Create base map
accident_map = folium.Map(location=[accidents['latitude'].mean(), 
                                  accidents['longitude'].mean()], 
                         zoom_start=12)

# Add heatmap
heat_data = [[row['latitude'], row['longitude']] for index, row in accidents.iterrows()]
HeatMap(heat_data, radius=15).add_to(accident_map)

# Save the map
accident_map.save('accident_hotspots.html')

# Interactive plotly version (if location data is available)
if 'latitude' in accidents.columns and 'longitude' in accidents.columns:
    fig = px.density_mapbox(accidents, lat='latitude', lon='longitude', 
                           radius=10, center=dict(lat=accidents['latitude'].mean(), 
                                               lon=accidents['longitude'].mean()), 
                           zoom=10, mapbox_style="stamen-terrain")
    fig.update_layout(title='Accident Density Map')
    fig.write_html('interactive_accident_map.html')

## 6. Correlation Analysis
# Create correlation matrix (for numerical data)
if 'severity' in accidents.columns:
    numerical_cols = accidents.select_dtypes(include=np.number).columns
    corr_matrix = accidents[numerical_cols].corr()
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0)
    plt.title('Correlation Matrix of Accident Factors')
    plt.savefig('correlation_matrix.png')
    plt.show()

print("\nAnalysis complete. Visualizations saved to current directory.")