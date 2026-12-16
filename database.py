

import sqlite3
import pandas as pd

# load CSV files to dataFrames
raw_df = pd.read_csv("weather_data.csv")
cleaned_df = pd.read_csv("weather_data_cleaned.csv")

# database connection
connection = sqlite3.connect("weather.db")

# save each dataframe to db table
raw_df.to_sql("raw_weather", connection, if_exists="replace", index=False)
cleaned_df.to_sql("cleaned_weather", connection, if_exists="replace", index=False)

# close database connection
connection.close()

print("Data successfully saved to database.")

# reconnect to database
connection = sqlite3.connect("weather.db")

# verify records
raw_count = pd.read_sql_query("SELECT COUNT(*) FROM raw_weather", connection)
cleaned_count = pd.read_sql_query("SELECT COUNT(*) FROM cleaned_weather", connection)

print("\nRaw data records:")
print(raw_count)

print("\nCleaned data records:")
print(cleaned_count)

connection.close()