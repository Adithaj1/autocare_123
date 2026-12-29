
from pathlib import Path
import csv
import random

from catalog import SERVICE_DEFINITIONS

OUTPUT = Path(__file__).parent / "data" / "maintenance_training_data.csv"
RANDOM = random.Random(2026)


def make_due_label(service, km_since, months_since, monthly_km, severe_use):
    """Create a sample label from transparent illustrative interval logic."""
    usage_factor = 0.82 if severe_use else 1.0
    if monthly_km >= 2500:
        usage_factor *= 0.94
    due_by_km = km_since >= service["interval_km"] * usage_factor
    due_by_time = months_since >= service["interval_months"] * usage_factor
    due = int(due_by_km or due_by_time)
    # Small label noise prevents the classifier from being only a copied threshold.
    if RANDOM.random() < 0.025:
        due = 1 - due
    return due


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "service_code", "km_since_service", "months_since_service",
        "avg_monthly_km", "severe_use", "vehicle_age_years", "due"
    ]
    rows = []
    for service in SERVICE_DEFINITIONS:
        for _ in range(900):
            km_since = RANDOM.randint(0, 50000)
            months_since = RANDOM.randint(0, 48)
            monthly_km = RANDOM.randint(200, 4000)
            severe_use = RANDOM.randint(0, 1)
            vehicle_age = round(RANDOM.uniform(0, 20), 1)
            rows.append({
                "service_code": service["code"],
                "km_since_service": km_since,
                "months_since_service": months_since,
                "avg_monthly_km": monthly_km,
                "severe_use": severe_use,
                "vehicle_age_years": vehicle_age,
                "due": make_due_label(service, km_since, months_since, monthly_km, severe_use),
            })

    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} synthetic training rows to {OUTPUT}")


if __name__ == "__main__":
    main()
