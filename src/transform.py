import logging
from datetime import datetime, timezone

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def transform_earthquake_data(raw_json):
    """Flattens nested USGS JSON into a list of tuples for Postgres."""
    logging.info("Starting data transformation...")

    clean_data = []
    features = raw_json.get("features", [])

    for feature in features:
        # 1. Extract the Bouncer's Primary Key
        eq_id = feature.get("id")

        # 2. Dig into the nested 'properties' dictionary
        props = feature.get("properties", {})

        # We use .get() so if a field is missing, it returns None instead of crashing
        mag = props.get("mag")
        place = props.get("place")
        url = props.get("url")

        # 3. Time Transformation (USGS gives time in milliseconds since 1970)
        # Postgres wants a clean Timestamp string.
        raw_time = props.get("time")
        raw_updated = props.get("updated")

        # Convert milliseconds to standard UTC datetime
        eq_time = (
            datetime.fromtimestamp(raw_time / 1000, tz=timezone.utc)
            if raw_time
            else None
        )
        eq_updated = (
            datetime.fromtimestamp(raw_updated / 1000, tz=timezone.utc)
            if raw_updated
            else None
        )

        # 4. Package it into a Tuple (matches our SQL table order perfectly)
        row = (eq_id, mag, place, eq_time, eq_updated, url)
        clean_data.append(row)

    logging.info(f"✅ Transformed {len(clean_data)} earthquakes into flat rows.")
    return clean_data
