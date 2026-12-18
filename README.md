# Weather and Electricity Price Analysis in Estonia

## Topic and Research Questions
This project analyzes how weather conditions (air temperature and wind speed) relate to hourly electricity spot prices in Estonia.

Research questions:
1. How does the average electricity price differ during periods of strong wind vs. weak wind?
2. Is there a linear correlation between wind speed, temperature, and electricity price?
3. What are the minimum, maximum, and average electricity prices during the observed period?

## Data Sources
- **Open-Meteo Forecast API**: hourly air temperature at 2 m (`temperature_2m`, °C) and wind speed at 10 m (`wind_speed_10m`, m/s) for Tallinn/Estonia.
- **Elering API**: hourly electricity market prices (`price`, EUR/MWh) for the Estonia (`ee`) price area.

## Data Processing and Merging
Both APIs are queried for the same UTC time range using the `requests` library. The JSON responses are parsed into `pandas` DataFrames, cleaned of missing values, and merged on `timestamp_utc` using an inner join. The combined dataset is saved to `data.csv`, and timestamps are converted to `Europe/Tallinn` local time for analysis and visualization.

## Analysis Results and Conclusions
Over the observed **73-hour** period:
- **Price range and average**: The average electricity price was **157.93 EUR/MWh**, ranging from a minimum of **89.43 EUR/MWh** to a maximum of **268.90 EUR/MWh**.
- **Wind speed comparison**: Hours with strong wind (at or above the median) had a lower average price (**150.47 EUR/MWh**) compared to hours with weak wind (**165.61 EUR/MWh**).
- **Correlations**: Linear correlations in this sample were weak (**-0.018** between wind speed and price; **-0.131** between temperature and price), indicating that short-term electricity prices are influenced by multiple factors beyond a single local weather measurement.

## Visualizations
- `diagram1.png` — line chart of electricity price and temperature over time in Estonia.
- `diagram2.png` — scatter plot showing the relationship between wind speed and electricity price.

## Limitations
- The dataset covers a short 3-day window and uses weather coordinates for a single location (Tallinn) rather than nationwide wind production or consumption data.
- Statistical correlation does not imply causation: electricity prices also depend on cross-border transmission capacity, demand peaks, and other power generation sources.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
