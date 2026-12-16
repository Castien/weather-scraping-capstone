# CODE THE DREAM - Weather Scraping Capstone

## Contents
1. Project Overview
2. Data Source
3. Website Selection
4. Data Collected
5. Technologies Used
6. Output Files
7. Data Cleaning and Transformation
8. Database
9. Streamlit Dashboard

## Project Overview

This project uses Python and Selenium to collect weather forecast data from the National Weather Service (NWS) for four major U.S. cities representing different time zones.

The collected data is saved to a CSV file, loaded into a Pandas DataFrame, and checked for missing values and duplicate records. The dataset is also enhanced with time-zone information before being saved as a cleaned CSV file.

## Data Source

Weather data is collected from the National Weather Service:

https://forecast.weather.gov/

I chose four major U.S. cities representing different time zones so I could collect and compare forecasts from different regions of the country.

The scraper retrieves the detailed forecast for these four cities:

- New York, New York — Eastern Time
- Chicago, Illinois — Central Time
- Denver, Colorado — Mountain Time
- Los Angeles, California — Pacific Time

## Website Selection

Why I Chose This Website
I initially considered using the Weather Around The World website suggested in the assignment. However, the scraping permissions were not clear.

I decided to use the National Weather Service for the following reasons:

1. NWS forecast pages provided an accessible source for collecting weather information.
2. NWS documentation states that its data is open and free to use, subject to reasonable rate limits and an identifying User-Agent header.
3. NWS provides consistent forecast information across its city forecast pages.

## Data Collected

The scraper extracts the following information:

- **City:** The city associated with the forecast.
- **Forecast Period:** The forecast time period, such as Today or Tonight.
- **Forecast Description:** The weather conditions and forecast details.

The time-zone column is added during data transformation.

## Technologies Used

- Python
- Selenium
- WebDriver Manager
- Pandas
- CSV
- SQLite
- Streamlit
- Plotly

The script retrieves the forecasts, saves the original data to `weather_data.csv`, loads the data into Pandas, performs data quality checks, adds time-zone information, and saves the transformed dataset to `weather_data_cleaned.csv`.

## Output Files

- **weather_data.csv:** Original scraped forecast data.
- **weather_data_cleaned.csv:** Transformed dataset with an additional time-zone column.
- **weather.db:** SQLite database containing the original and cleaned weather data.
- **streamlit_app.py:** Python script used to run the interactive weather dashboard.

## Data Cleaning and Transformation

The project uses Pandas to:

- Remove leading and trailing whitespace from city names.
- Check for missing values.
- Check for duplicate records.
- Add time-zone information based on the city.

The original CSV is preserved separately from the transformed dataset.

## Database

The project uses SQLite to store both the original scraped data and the cleaned data.

The CSV files are imported into separate tables in a database named `weather.db`.

### Database Tables

- **raw_weather:** Stores the original forecast data from `weather_data.csv`.
- **cleaned_weather:** Stores the cleaned data from `weather_data_cleaned.csv`.

Keeping both tables allows us to compare the original data with the cleaned data.

### Database Implementation

The database script uses Python's `sqlite3` module and Pandas to:

- Connect to the SQLite database.
- Load both CSV files into Pandas DataFrames.
- Save each DataFrame to its own database table.
- Replace the existing tables when the script is run again.
- Check the number of records in each table to make sure the data was imported.

The database can be created or updated by running:

```bash
python database.py
```

## Streamlit Dashboard

The project includes an interactive Streamlit dashboard that uses the weather data stored in `weather.db`.

The dashboard allows users to explore forecasts for the four cities using filters for city, day of the week, and Day or Night forecasts.

### Dashboard Visualizations

The dashboard includes the following visualizations:

1. **Temperature Forecast:** Displays forecast high, low, and future temperatures.
2. **Rain Probability:** Compares the stated chance of precipitation.
3. **Weather Conditions:** Compares sunny, cloudy, rainy, snowy, and windy forecasts.
4. **Day vs. Night Temperatures:** Compares extracted temperatures by time of day.
5. **Wind Conditions:** Displays forecast wind speeds and gusts.

The dashboard also includes summary metrics and a table displaying the filtered forecast details.

### Running the Dashboard

To run the dashboard, use the following command:

```bash
streamlit run streamlit_app.py
```

The dashboard will open in a web browser.

### Dashboard Screenshot

Screenshots of the completed dashboard are included below.

![Weather Dashboard](screenshots/dashboard0.png)
![Weather Dashboard](screenshots/dashboard1.png)
![Weather Dashboard](screenshots/dashboard2.png)
![Weather Dashboard](screenshots/dashboard3.png)
![Weather Dashboard](screenshots/dashboard4.png)
![Weather Dashboard](screenshots/dashboard5.png)
![Weather Dashboard](screenshots/dashboard6.png)