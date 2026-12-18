from datetime import datetime, timedelta, timezone
import matplotlib.pyplot as plt
import pandas as pd
import requests


def fetch_weather_estonia(start_date: str, end_date: str) -> pd.DataFrame:
    """Fetch hourly temperature and wind speed for Tallinn/Estonia from Open-Meteo."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 59.437,
        "longitude": 24.7536,
        "hourly": "temperature_2m,wind_speed_10m",
        "wind_speed_unit": "ms",
        "timezone": "UTC",
        "start_date": start_date,
        "end_date": end_date,
    }
    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()

    hourly = data.get("hourly", {})
    df = pd.DataFrame({
        "timestamp_utc": pd.to_datetime(hourly.get("time", []), utc=True),
        "temperature_c": hourly.get("temperature_2m", []),
        "wind_speed_ms": hourly.get("wind_speed_10m", []),
    })
    return df.dropna(subset=["timestamp_utc", "temperature_c", "wind_speed_ms"])


def fetch_elering_price(start_dt: datetime, end_dt: datetime) -> pd.DataFrame:
    """Fetch hourly electricity prices (Estonia) from Elering API."""
    url = "https://dashboard.elering.ee/api/nps/price"
    params = {
        "start": start_dt.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "end": end_dt.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
    }
    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    payload = response.json()

    rows = payload.get("data", {}).get("ee", [])
    records = []
    for item in rows:
        ts = item.get("timestamp")
        price = item.get("price")
        if ts is not None and price is not None:
            records.append({
                "timestamp_utc": pd.to_datetime(ts, unit="s", utc=True),
                "price_eur_mwh": float(price),
            })
    return pd.DataFrame(records)


def analyze_and_plot(df: pd.DataFrame) -> None:
    """Run data analysis and save two charts."""
    if df.empty:
        print("No data available for analysis.")
        return

    df = df.copy()
    df["local_time"] = df["timestamp_utc"].dt.tz_convert("Europe/Tallinn")
    df["hour"] = df["local_time"].dt.hour

    # 1. Basic price statistics
    print(f"Average price: {df['price_eur_mwh'].mean():.2f} EUR/MWh")
    print(
        f"Min / Max price: {df['price_eur_mwh'].min():.2f} / "
        f"{df['price_eur_mwh'].max():.2f} EUR/MWh"
    )

    # 2. Average price by wind speed group (combined analysis of both APIs)
    median_wind = df["wind_speed_ms"].median()
    df["wind_group"] = df["wind_speed_ms"].apply(
        lambda w: "Strong wind" if w >= median_wind else "Weak wind"
    )
    wind_summary = df.groupby("wind_group", as_index=False)["price_eur_mwh"].mean()
    print("\nAverage electricity price by wind group:")
    print(wind_summary.to_string(index=False))

    # 3. Correlation between wind speed, temperature, and electricity price
    corr_wind_price = df["wind_speed_ms"].corr(df["price_eur_mwh"])
    corr_temp_price = df["temperature_c"].corr(df["price_eur_mwh"])
    print(f"\nCorrelation (wind speed vs price): {corr_wind_price:.3f}")
    print(f"Correlation (temperature vs price): {corr_temp_price:.3f}")

    # Peak price hours
    peak_row = df.loc[df["price_eur_mwh"].idxmax()]
    print(
        f"\nHighest price: {peak_row['price_eur_mwh']:.2f} EUR/MWh "
        f"at {peak_row['local_time'].strftime('%Y-%m-%d %H:%M')}"
    )

    # Chart 1: Electricity price and temperature over time
    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax1.plot(df["local_time"], df["price_eur_mwh"], color="tab:blue", label="Price (EUR/MWh)")
    ax1.set_xlabel("Local Time (Europe/Tallinn)")
    ax1.set_ylabel("Price (EUR/MWh)", color="tab:blue")
    ax1.tick_params(axis="x", rotation=30)
    ax1.tick_params(axis="y", labelcolor="tab:blue")

    ax2 = ax1.twinx()
    ax2.plot(
        df["local_time"],
        df["temperature_c"],
        color="tab:red",
        linestyle="--",
        label="Temperature (°C)",
    )
    ax2.set_ylabel("Temperature (°C)", color="tab:red")
    ax2.tick_params(axis="y", labelcolor="tab:red")

    plt.title("Electricity Price and Temperature in Estonia")
    fig.tight_layout()
    plt.savefig("diagram1.png", dpi=150)
    plt.close()

    # Chart 2: Scatter plot of wind speed vs electricity price
    plt.figure(figsize=(8, 5))
    plt.scatter(df["wind_speed_ms"], df["price_eur_mwh"], alpha=0.7, color="tab:green")
    plt.xlabel("Wind Speed (m/s)")
    plt.ylabel("Electricity Price (EUR/MWh)")
    plt.title("Electricity Price vs Wind Speed in Estonia")
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig("diagram2.png", dpi=150)
    plt.close()


def main() -> None:
    end_dt = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    start_dt = end_dt - timedelta(days=3)

    start_date = start_dt.strftime("%Y-%m-%d")
    end_date = end_dt.strftime("%Y-%m-%d")

    try:
        weather_df = fetch_weather_estonia(start_date, end_date)
        price_df = fetch_elering_price(start_dt, end_dt)
    except requests.RequestException as err:
        print(f"API request error: {err}")
        return

    merged = pd.merge(weather_df, price_df, on="timestamp_utc", how="inner")
    merged = merged.sort_values("timestamp_utc").drop_duplicates(subset=["timestamp_utc"])

    merged.to_csv("data.csv", index=False)
    print(f"Saved {len(merged)} rows to data.csv")

    analyze_and_plot(merged)


if __name__ == "__main__":
    main()
