
import sqlite3
import pandas as pd
import streamlit as st
import plotly.express as px

# connect to weather database
conn = sqlite3.connect("weather.db")

# load cleaned weather data into dataFrame
df = pd.read_sql_query("SELECT * FROM cleaned_weather", conn)

# close database connection
conn.close()

# categorize forecast periods as day or night
df["time_of_day"] = df["forecast_period"].apply(lambda period: "Night"
    if period == "Tonight" or period.endswith("Night")
    else "Day"
)

# Note to self:
# Regex methods to try:
# (?i) - ignore uppercase/lowercase differences
# \s+ - match one or more spaces
# (?:word1|word2) - match either words
# (\d+) - get one or more digits
# [0] - select first extracted column from result

# realized there are no Wednesday entries because initial data was scraped on a holiday week
# Wednesday labeled as Thanksgiving Day
# converting directly for the assignment to save time, but future updates can account for holidays

# extract high temperatures from forecast descriptions
df["high_temperature"] = pd.to_numeric(df["forecast_description"].str.extract(r"(?i)high\s+(?:near|around)\s+(\d+)")[0])

# extract low temperatures from forecast descriptions
df["low_temperature"] = pd.to_numeric(df["forecast_description"].str.extract(r"(?i)low\s+(?:near|around)\s+(\d+)")[0])

# extract temperature 'rising' or 'falling' forecasts into separate column
df["future_temperature"] = pd.to_numeric(df["forecast_description"].str.extract(r"(?i)temperature\s+(?:rising|falling)\s+to\s+around\s+(\d+)")[0])

# extract time of 'rising' or 'falling' forecasts
df["future_temperature_time"] = df["forecast_description"].str.extract(r"(?i)temperature\s+(?:rising|falling)\s+to\s+around\s+\d+\s+by\s+(\d+\s*(?:am|pm))")[0]

# combine the temperature and time for display
df["future_temperature_display"] = df.apply(lambda row: f"{int(row['future_temperature'])} ({row['future_temperature_time']})"
    if pd.notna(row["future_temperature"]) and pd.notna(row["future_temperature_time"])
    else None, axis=1
)

# extract rain forecasts
rain_percent = df["forecast_description"].str.extract(r"(\d+)\s*percent chance of rain")[0]
rain_precipitation = df["forecast_description"].str.extract(r"chance of precipitation is (\d+)%")[0]
df["rain_probability"] = rain_percent.fillna(rain_precipitation).astype(float)

# extract maximum stated wind speeds
df["wind_speed_max"] = df["forecast_description"].str.extract(r"wind.*?(?:\d+ to )?(\d+) mph")[0].astype(float)

# extract maximum stated wind gusts
df["wind_gust"] = df["forecast_description"].str.extract(r"gusts? as high as (\d+) mph")[0].astype(float)

# identify weather conditions in forecast descriptions
df["sunny"] = df["forecast_description"].str.contains("sunny|clear", case=False, na=False)
df["cloudy"] = df["forecast_description"].str.contains("cloudy|overcast", case=False, na=False)
df["rain"] = df["forecast_description"].str.contains("rain", case=False, na=False)
df["snow"] = df["forecast_description"].str.contains("snow", case=False, na=False)
df["windy"] = df["forecast_description"].str.contains("windy|breezy|blustery", case=False, na=False)

# display dashboard title and description
st.title("U.S. Weather Dashboard")
st.write("National Weather Service Forecasts")

# sidebar filters
st.sidebar.header("Filter Options")

# get available cities from the database
cities = sorted(df["city"].dropna().unique())

# add option: view all cities
selected_city = st.sidebar.selectbox("Select City", ["All Cities"] + list(cities))

# get available days of the week
weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# add filter: day of the week
selected_day = st.sidebar.selectbox("Select Day of the Week", ["All Days"] + weekdays)

# add filter: day or night forecasts
selected_time = st.sidebar.selectbox("Select Day or Night", ["All", "Day", "Night"])

# apply selected filters to separate copy
filtered_df = df.copy()

if selected_city != "All Cities":
    filtered_df = filtered_df[filtered_df["city"] == selected_city]

# filter by day of the week
if selected_day != "All Days":
    if selected_day == "Wednesday":
        filtered_df = filtered_df[filtered_df["forecast_period"].str.startswith("Wednesday") | (filtered_df["forecast_period"] == "Thanksgiving Day")]
    else:
        filtered_df = filtered_df[filtered_df["forecast_period"].str.startswith(selected_day)]

# filter by day or night
if selected_time != "All":
    filtered_df = filtered_df[filtered_df["time_of_day"] == selected_time]

# display summary metrics
st.subheader("Forecast Summary")

col1, col2, col3 = st.columns(3)

# number of forecast entries matching filters
with col1:
    st.metric("Forecast Periods", len(filtered_df))

# number of cities represented in entries
with col2:
    st.metric("Cities", filtered_df["city"].nunique())

# number of entries explicitly reporting precipitation percentage
with col3:
    st.metric("Forecasts with Rain Chance", filtered_df["rain_probability"].notna().sum())

# prepare temperature chart data
temperature_df = filtered_df.copy()
temperature_df["forecast_period"] = temperature_df["forecast_period"].replace("Thanksgiving Day", "Wednesday")

# create temperature chart
temp_line_chart = px.line(temperature_df, x="forecast_period", y=["high_temperature", "low_temperature", "future_temperature"], color="city", markers=True,
    title="Forecast Temperatures by City",
    labels={"forecast_period": "Forecast Period", "value": "Temperature (°F)", "variable": "Temperature Type", "city": "City"})
temp_line_chart.update_traces(connectgaps=True)

# create rain probability chart
rain_chart = px.bar(filtered_df, x="forecast_period", y="rain_probability", color="city", barmode="group",
    title="Chance of Precipitation by City",
    labels={"forecast_period": "Forecast Period", "rain_probability": "Chance of Precipitation (%)", "city": "City"})

# create weather conditions chart
conditions = filtered_df.groupby("city")[["sunny", "cloudy", "rain", "snow", "windy"]].sum().reset_index()
conditions_chart = px.bar(conditions, x="city", y=["sunny", "cloudy", "rain", "snow", "windy"], barmode="group",
    title="Forecast Conditions by City",
    labels={"city": "City", "value": "Number of Forecasts", "variable": "Weather Condition"})

# create day vs. night temperature chart
day_night = filtered_df.groupby(["city", "time_of_day"])[["high_temperature", "low_temperature"]].mean().reset_index()
day_night_chart = px.bar(day_night, x="city", y=["high_temperature", "low_temperature"], color="time_of_day", barmode="group",
    title="Day vs. Night Temperatures by City",
    labels={"city": "City", "value": "Temperature (°F)", "variable": "Temperature Type", "time_of_day": "Time of Day"})

# create wind conditions chart
wind_chart = px.bar(filtered_df, x="forecast_period", y=["wind_speed_max", "wind_gust"], color="city", barmode="group",
    title="Wind Speeds and Gusts by City",
    labels={"forecast_period": "Forecast Period", "value": "Wind Speed (mph)", "variable": "Wind Measurement", "city": "City"})

# display temperature and rain charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Temperature Forecast")
    st.plotly_chart(temp_line_chart)

with col2:
    st.subheader("Rain Probability")
    st.plotly_chart(rain_chart)

# display weather conditions and Day vs. Night charts
col3, col4 = st.columns(2)

with col3:
    st.subheader("Weather Conditions")
    st.plotly_chart(conditions_chart)

with col4:
    st.subheader("Day vs. Night Temperatures")
    st.plotly_chart(day_night_chart)

# display wind chart
st.subheader("Wind Conditions")
st.plotly_chart(wind_chart)

# display filtered weather details
# st.subheader("Weather Forecast Details")
# st.dataframe(filtered_df)

# replaced with expandable table for space
with st.expander("View Weather Forecast Details"):
    st.dataframe(filtered_df)
