import logging
from extract import fetch_earthquake_data
from transform import transform_earthquake_data
from load import load_earthquakes

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    logging.info("🚀 Tectonic ETL Pipeline Initiated.")

    # 1. Extract
    raw_data = fetch_earthquake_data()

    if not raw_data or "features" not in raw_data:
        logging.error("❌ Invalid data received from USGS.")
        return

    # 2. Transform
    clean_data = transform_earthquake_data(raw_data)

    if not clean_data:
        logging.warning("⚠️ No earthquake data to load this run.")
        return

    # 3. Load
    load_earthquakes(clean_data)

    logging.info("🏁 Pipeline execution complete.")


if __name__ == "__main__":
    main()
