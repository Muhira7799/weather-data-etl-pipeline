# Weather Data ETL Pipeline

## Project Overview

This project demonstrates a basic ETL (Extract, Transform, Load) pipeline using real-time weather data from the OpenWeather API.

The pipeline extracts weather information for three cities, transforms the data into a clean and structured Pandas DataFrame, stores the processed data as a CSV file, and performs basic analysis.

## Data Source

The weather data was collected from the OpenWeather API.

Website:
https://openweathermap.org/api

The cities analyzed were:
- Kigali
- Cape Town
- Zanzibar

## ETL Process

### 1. Extract

Weather data was retrieved from the OpenWeather API using Python and the Requests library.

The following fields were extracted:
- City Name
- Temperature
- Humidity
- Weather Condition
- Wind Speed
- Date and Time

### 2. Transform

The extracted data was transformed using Pandas.

The transformation process included:
- Converting the extracted data into a Pandas DataFrame
- Renaming columns
- Converting data types
- Checking for missing values
- Preparing a clean dataset for analysis

No missing values were found in the final dataset.

### 3. Load

The transformed weather data was saved as a CSV file:

`processed_weather_data.csv`

This file can be used for future analysis.

## Tools Used

- Python
- Pandas
- Requests
- OpenWeather API
- VS Code

## Steps Taken

1. Connected to the OpenWeather API using an API key.
2. Extracted weather data for Kigali, Cape Town, and Zanzibar.
3. Organized the extracted data using Pandas.
4. Renamed and converted columns where necessary.
5. Checked for missing values.
6. Saved the transformed dataset as a CSV file.
7. Compared temperature, humidity, and weather conditions across the cities.

## Key Findings

- Kigali recorded the highest temperature at 29.04°C.
- Cape Town recorded the highest humidity at 63%.
- Cape Town experienced light rain during the data collection.
- Kigali and Cape Town recorded broken clouds.

## Conclusion

This project demonstrated the basic ETL process of extracting data from an external API, transforming it into a structured format, storing it for future use, and performing basic analysis.

The project also provided practical experience with Python, Pandas, Requests, APIs, and data pipelines.