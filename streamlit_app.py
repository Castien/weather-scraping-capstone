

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

# categorize forecast periods as 'Day' or 'Night'
df["time_of_day"] = df["forecast_period"].apply(lambda period: "Night" if "Night" in period else "Day")

# display dashboard title and description
st.title("U.S. Weather Dashboard")
st.write("National Weather Service Forecasts")

# testing display loaded data
# st.subheader("Weather Data")
# st.dataframe(df)

# Note to self:
# unique() gets each city only once.
# dropna() excludes missing city values
# sorted() puts cities in alphabetical order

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

# # get available forecast periods
# periods = sorted(df["forecast_period"].dropna().unique())

# # add option: view all forecast periods
# selected_period = st.sidebar.selectbox("Select Forecast Period", ["All Periods"] + list(periods))

# add filter: 'Day' or 'Night' forecasts
selected_time = st.sidebar.selectbox("Select Day or Night", ["All", "Day", "Night"])

# apply selected filters to separate copy
filtered_df = df.copy()

# creates selection menu in the sidebar, keeps only matching rows
if selected_city != "All Cities":
    filtered_df = filtered_df[filtered_df["city"] == selected_city]

# if selected_period != "All Periods":
#     filtered_df = filtered_df[filtered_df["forecast_period"] == selected_period]

# filter by day of the week

# if selected_day != "All Days":
#     filtered_df = filtered_df[filtered_df["forecast_period"].str.startswith(selected_day)]

# Note: I realized there were no Wednesday entries because my initial data was pulled the week of the holiday, 
# so Wednesday is labeled as Thanksgiving Day.
# If I have time, can do holiday date conversion, but for now, I'll filter it to read as Wednesday.

if selected_day != "All Days":
    if selected_day == "Wednesday":
        filtered_df = filtered_df[filtered_df["forecast_period"].str.startswith("Wednesday")|(filtered_df["forecast_period"] == "Thanksgiving Day")]
    else:
        filtered_df = filtered_df[filtered_df["forecast_period"].str.startswith(selected_day)]

# filter by 'Day' or 'Night'
if selected_time != "All":
    filtered_df = filtered_df[filtered_df["time_of_day"] == selected_time]

# display filtered data
st.subheader("Weather Forecast Details")
st.dataframe(filtered_df)


