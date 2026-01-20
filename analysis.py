
# Transit Performance Analysis
# Phases 1 to 6 Implementation

import json
import pandas as pd
from datetime import datetime

def safe_get(data, path, default=None):
    current = data
    for key in path:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current

def parse_timestamp(ts):
    if ts is None:
        return None
    if isinstance(ts, dict) and "$numberLong" in ts:
        return datetime.fromtimestamp(int(ts["$numberLong"]) / 1000)
    if isinstance(ts, str):
        try:
            return datetime.fromisoformat(ts)
        except ValueError:
            return None
    return None

# Load data
with open("data/Swift_Assignment_Dataset.json", "r") as f:
    raw_data = json.load(f)

shipment_rows = []
all_events = []

for response in raw_data:
    for shipment in response.get("trackDetails", []):

        shipment_rows.append({
            "tracking_number": shipment.get("trackingNumber"),
            "carrier_code": shipment.get("carrierCode"),
            "service_type": safe_get(shipment, ["service", "type"]),
            "service_description": safe_get(shipment, ["service", "description"]),
            "package_weight_kg": safe_get(shipment, ["packageWeight", "value"]),
            "packaging_type": safe_get(shipment, ["packaging", "type"]),
            "origin_city": safe_get(shipment, ["shipperAddress", "city"]),
            "origin_state": safe_get(shipment, ["shipperAddress", "stateOrProvinceCode"]),
            "origin_pincode": safe_get(shipment, ["shipperAddress", "postalCode"]),
            "destination_city": safe_get(shipment, ["destinationAddress", "city"]),
            "destination_state": safe_get(shipment, ["destinationAddress", "stateOrProvinceCode"]),
            "destination_pincode": safe_get(shipment, ["destinationAddress", "postalCode"]),
        })

        for ev in shipment.get("events", []):
            all_events.append({
                "tracking_number": shipment.get("trackingNumber"),
                "event_type": ev.get("eventType"),
                "event_description": ev.get("eventDescription"),
                "event_datetime": parse_timestamp(ev.get("timestamp")),
                "arrival_location": ev.get("arrivalLocation"),
                "city": safe_get(ev, ["address", "city"]),
                "state": safe_get(ev, ["address", "stateOrProvinceCode"]),
                "postal_code": safe_get(ev, ["address", "postalCode"]),
            })

shipments_df = pd.DataFrame(shipment_rows)
events_df = pd.DataFrame(all_events).dropna(subset=["event_datetime"])

events_df["is_pickup"] = events_df["event_type"] == "PU"
events_df["is_delivery"] = events_df["event_type"] == "DL"
events_df["is_out_for_delivery"] = events_df["event_type"] == "OD"
events_df["is_facility_event"] = events_df["arrival_location"].fillna("").str.contains("FACILITY", case=False)

metrics = []

for tn, grp in events_df.groupby("tracking_number"):
    grp = grp.sort_values("event_datetime")
    pu = grp[grp["is_pickup"]]["event_datetime"]
    dl = grp[grp["is_delivery"]]["event_datetime"]

    pickup = pu.iloc[0] if not pu.empty else None
    delivery = dl.iloc[-1] if not dl.empty else None

    total_hours = (delivery - pickup).total_seconds() / 3600 if pickup and delivery else None
    facilities = grp[grp["is_facility_event"]][["city", "state", "postal_code"]].drop_duplicates()

    metrics.append({
        "tracking_number": tn,
        "pickup_datetime_ist": pickup,
        "delivery_datetime_ist": delivery,
        "total_transit_hours": total_hours,
        "num_facilities_visited": len(facilities),
        "num_in_transit_events": (grp["event_type"] == "IT").sum(),
        "time_in_inter_facility_transit_hours": None,
        "avg_hours_per_facility": total_hours / len(facilities) if total_hours and len(facilities) else None,
        "num_out_for_delivery_attempts": grp["is_out_for_delivery"].sum(),
        "first_attempt_delivery": grp["is_out_for_delivery"].sum() == 1,
        "delivery_location_type": grp.iloc[-1]["arrival_location"],
        "total_events_count": len(grp)
    })

metrics_df = pd.DataFrame(metrics)
final_df = shipments_df.merge(metrics_df, on="tracking_number", how="left")
final_df["is_express_service"] = final_df["service_type"].fillna("").str.contains("EXPRESS", case=False)

final_df.to_csv("output/transit_performance_detailed.csv", index=False)

summary = pd.DataFrame([{
    "total_shipments_analyzed": final_df.shape[0],
    "avg_transit_hours": final_df["total_transit_hours"].mean(),
    "median_transit_hours": final_df["total_transit_hours"].median(),
    "std_dev_transit_hours": final_df["total_transit_hours"].std(),
    "min_transit_hours": final_df["total_transit_hours"].min(),
    "max_transit_hours": final_df["total_transit_hours"].max(),
    "avg_facilities_per_shipment": final_df["num_facilities_visited"].mean(),
    "median_facilities_per_shipment": final_df["num_facilities_visited"].median(),
    "pct_first_attempt_delivery": final_df["first_attempt_delivery"].mean() * 100,
    "avg_out_for_delivery_attempts": final_df["num_out_for_delivery_attempts"].mean()
}])

summary.to_csv("output/transit_performance_summary.csv", index=False)
