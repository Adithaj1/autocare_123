
from __future__ import annotations

import csv
from pathlib import Path
from functools import lru_cache

import numpy as np
from sklearn.ensemble import RandomForestClassifier

from catalog import SERVICE_DEFINITIONS

BASE_DIR = Path(__file__).resolve().parent
DATASET = BASE_DIR / "data" / "maintenance_training_data.csv"
FEATURES = [
    "km_since_service",
    "months_since_service",
    "avg_monthly_km",
    "severe_use",
    "vehicle_age_years",
]


@lru_cache(maxsize=1)
def load_models():
    """Train one Random Forest classifier for each service from the CSV."""
    grouped = {service["code"]: {"x": [], "y": []} for service in SERVICE_DEFINITIONS}
    with DATASET.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            bucket = grouped.get(row["service_code"])
            if bucket is None:
                continue
            bucket["x"].append([float(row[name]) for name in FEATURES])
            bucket["y"].append(int(row["due"]))

    models = {}
    for service in SERVICE_DEFINITIONS:
        bucket = grouped[service["code"]]
        model = RandomForestClassifier(
            n_estimators=80,
            max_depth=9,
            min_samples_leaf=3,
            class_weight="balanced_subsample",
            random_state=42,
            n_jobs=-1,
        )
        model.fit(np.asarray(bucket["x"], dtype=float), np.asarray(bucket["y"], dtype=int))
        models[service["code"]] = model
    return models


def recommend_services(car, service_history):
    """Return model predictions and transparent context for every service.

    `service_history` maps service code to its latest {odometer_km, service_date}.
    Missing history is explicitly flagged and approximated from the car's age
    and odometer so that users can see when the model has incomplete data.
    """
    models = load_models()
    from datetime import date, datetime
    today = date.today()
    vehicle_age = max(0, today.year - int(car["year"]))
    monthly_km = max(100, int(car["avg_monthly_km"] or 1000))
    severe_use = 1 if car["driving_condition"] in ("city", "severe") else 0
    recommendations = []

    for service in SERVICE_DEFINITIONS:
        record = service_history.get(service["code"])
        if record:
            km_since = max(0, int(car["mileage"]) - int(record["odometer_km"]))
            try:
                serviced_on = datetime.strptime(record["service_date"], "%Y-%m-%d").date()
                months_since = max(0, (today.year - serviced_on.year) * 12 + today.month - serviced_on.month)
            except (TypeError, ValueError):
                months_since = max(1, vehicle_age * 12)
            history_known = True
        else:
            # No record is not proof that service was never done. This estimate
            # is deliberately visible so users know to correct their history.
            km_since = int(car["mileage"])
            months_since = max(1, vehicle_age * 12)
            history_known = False

        features = np.asarray([[
            km_since,
            months_since,
            monthly_km,
            severe_use,
            vehicle_age,
        ]], dtype=float)
        model = models[service["code"]]
        probabilities = model.predict_proba(features)[0]
        classes = list(model.classes_)
        due_probability = float(probabilities[classes.index(1)]) if 1 in classes else 0.0
        predicted_due = due_probability >= 0.55

        km_limit = service["interval_km"] * (0.82 if severe_use else 1.0)
        if monthly_km >= 2500:
            km_limit *= 0.94
        month_limit = service["interval_months"] * (0.82 if severe_use else 1.0)
        reasons = []
        if km_since >= km_limit:
            reasons.append(f"{km_since:,} km since the last recorded service is around/above the demo {int(km_limit):,} km interval")
        if months_since >= month_limit:
            reasons.append(f"{months_since} months since the last recorded service is around/above the demo {int(month_limit)}-month interval")
        if severe_use:
            reasons.append("city/severe driving was selected, so the model applies a more cautious usage factor")
        if not history_known:
            reasons.append("no service record was entered; the model uses the car's odometer and age as an estimate")
        if not reasons:
            reasons.append("current mileage and service-age inputs are below the illustrative maintenance thresholds")

        recommendations.append({
            **service,
            "probability": due_probability,
            "confidence_percent": round(due_probability * 100),
            "predicted_due": predicted_due,
            "km_since_service": km_since,
            "months_since_service": months_since,
            "history_known": history_known,
            "reason": "; ".join(reasons),
        })

    recommendations.sort(key=lambda item: (item["predicted_due"], item["probability"]), reverse=True)
    return recommendations
