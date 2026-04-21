import requests
import time
import logging

# Set up our professional logging format
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def fetch_earthquake_data():
    url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_hour.geojson"

    # Your exact Socratic logic: 60s (1m), 300s (5m), 600s (10m)
    delays = [60, 300, 600]

    for attempt, delay in enumerate(delays, start=1):
        try:
            logging.info(f"Attempt {attempt}: Fetching tectonic data...")

            # timeout=10 prevents our script from hanging forever if the server is frozen
            response = requests.get(url, timeout=10)

            # This automatically triggers an exception if the API returns a 404 or 500 error
            response.raise_for_status()

            logging.info("✅ Data fetched successfully!")
            return response.json()

        except requests.exceptions.RequestException as e:
            logging.warning(f"❌ Attempt {attempt} failed. Error: {e}")

            if attempt < len(delays):
                logging.info(f"Waiting {delay // 60} minutes before retrying...")
                time.sleep(delay)
            else:
                logging.error("💀 All retry attempts exhausted. Giving up.")
                raise  # We want the script to crash here so Cron registers the exit code 1


if __name__ == "__main__":
    # Test the function if we run this file directly
    data = fetch_earthquake_data()
    print(f"Extracted {len(data['features'])} earthquakes.")
