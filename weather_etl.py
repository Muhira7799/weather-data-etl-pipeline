import requests
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
# API Key
API_KEY = ""

# OpenWeather API URL
url = "https://api.openweathermap.org/data/2.5/weather"

# Cities to collect weather data from
cities = ["Kigali", "Cape Town", "Zanzibar"]

# List to store extracted data
weather_data = []

# Extract weather data for each city
for city in cities:

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)

    # Check if API request was successful
    if response.status_code == 200:

        data = response.json()

        city_data = {
            "City Name": data["name"],
            "Temperature": data["main"]["temp"],
            "Humidity": data["main"]["humidity"],
            "Weather Condition": data["weather"][0]["description"],
            "Wind Speed": data["wind"]["speed"],
            "Date and Time": pd.to_datetime(data["dt"], unit="s")
        }

        weather_data.append(city_data)

    else:
        print(f"Failed to retrieve data for {city}")
        print(response.json())


# Convert extracted data into a DataFrame
df = pd.DataFrame(weather_data)
# Rename columns
df = df.rename(columns={
    "City Name": "City",
    "Temperature": "Temperature_C",
    "Weather Condition": "Weather",
    "Wind Speed": "Wind_Speed_m_s",
    "Date and Time": "Date_Time"
})

# Convert data types
df["Temperature_C"] = pd.to_numeric(df["Temperature_C"])
df["Humidity"] = pd.to_numeric(df["Humidity"])
df["Wind_Speed_m_s"] = pd.to_numeric(df["Wind_Speed_m_s"])
df["Date_Time"] = pd.to_datetime(df["Date_Time"])

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display transformed dataset
print("\nTransformed Weather Data:")
print(df)

# Display extracted data
print("\nExtracted Weather Data:")
print(df)

# Save transformed data to CSV
df.to_csv("processed_weather_data.csv", index=False)

print("\nWeather data saved successfully to processed_weather_data.csv")


# Task 4: Basic Analysis

# Compare temperatures across cities
highest_temperature_city = df.loc[df["Temperature_C"].idxmax()]

print("\nTemperature Comparison:")
print(df[["City", "Temperature_C"]])

print(
    f"\nCity with the highest temperature: "
    f"{highest_temperature_city['City']} "
    f"({highest_temperature_city['Temperature_C']}°C)"
)


# Compare humidity across cities
highest_humidity_city = df.loc[df["Humidity"].idxmax()]

print("\nHumidity Comparison:")
print(df[["City", "Humidity"]])

print(
    f"\nCity with the highest humidity: "
    f"{highest_humidity_city['City']} "
    f"({highest_humidity_city['Humidity']}%)"
)

# Compare weather conditions
print("\nWeather Conditions:")
print(df[["City", "Weather"]])