"""Reference quotes and company-scoped international shipments."""
import math
import os
from uuid import uuid4

from backend.database.connection import execute_insert, execute_query, execute_update, rows_to_dicts
from backend.services.routing_service import calculate_distance

SEA = (35, 1.35, 0.016, 0.018, 0.12)
MODES = {
    "SEA_FCL": SEA,
    "SEA_LCL": SEA,
    "RAIL_CROSS_BORDER": (55, 1.25, 0.028, 0.045, 0.08),
    "ROAD_CROSS_BORDER": (50, 1.30, 0.092, 0.085, 0.10),
    "AIR_CARGO": (750, 1.05, 0.602, 0.480, 0.15),
}
CUSTOMS_STATUSES = ("DECLARATION_READY", "IN_CUSTOMS", "CLEARED", "IN_TRANSIT", "ARRIVED")


def get_overview(company_id: int) -> dict:
    hubs = rows_to_dicts(execute_query("SELECT * FROM international_hubs ORDER BY id"))
    shipments = rows_to_dicts(execute_query(
        """SELECT s.*, h.region AS destination_region FROM international_shipments s
           LEFT JOIN international_hubs h ON h.id = s.destination_hub_id
           WHERE s.company_id = ? ORDER BY s.id DESC""", (company_id,),
    ))
    metrics = ("cargo_weight_tons", "cargo_volume_cbm", "total_cost_usd", "total_cost_vnd",
               "co2_saved_vs_air_kg", "cbam_carbon_tax_usd")
    return {"hubs": hubs, "shipments": shipments, "is_reference_estimate": True, "kpis": {
        "shipment_count": len(shipments),
        **{metric: round(sum(row[metric] or 0 for row in shipments), 2) for metric in metrics},
    }}


def get_hubs(origin_id: int, destination_id: int) -> dict:
    return {row["id"]: dict(row) for row in execute_query(
        "SELECT * FROM international_hubs WHERE id IN (?, ?)", (origin_id, destination_id),
    )}


def build_quote(origin: dict, destination: dict, mode: str, incoterm: str, hs_code: str,
                weight: float, cargo_value: float, *, exchange_rate: float = 25000) -> dict:
    speed, multiplier, emission_rate, cost_rate, fuel_surcharge = MODES[mode]
    # The routing helper already applies the sea multiplier of 1.35.
    great_circle = calculate_distance(origin["lat"], origin["lng"], destination["lat"], destination["lng"]) / 1.35
    distance = great_circle * multiplier
    emissions = distance * weight * emission_rate
    air_emissions = great_circle * MODES["AIR_CARGO"][1] * weight * MODES["AIR_CARGO"][2]
    freight = round(distance * weight * cost_rate * (1 + fuel_surcharge), 2)
    insurance = round(cargo_value * .005, 2) if incoterm in {"CIF", "DDP"} else 0
    # shortcut: illustrative HS chapter rates and carbon price, replace with tariff and embedded-emissions data for customs filing.
    duty_rate = {"84": .02, "72": .05, "76": .06}.get(hs_code[:2], .03)
    customs = round(destination["handling_fee_usd"] + cargo_value * duty_rate, 2)
    cbam = round(emissions * .085, 2) if destination["region"] == "EU" else 0
    total = round(freight + insurance + customs + cbam, 2)
    return {
        "transport_mode": mode,
        "distance_km": round(distance, 2),
        "estimated_transit_days": round((distance / speed + origin["customs_clearance_hours"] + destination["customs_clearance_hours"]) / 24, 2),
        "freight_cost_usd": freight,
        "insurance_usd": insurance,
        "customs_duty_usd": customs,
        "cbam_carbon_tax_usd": cbam,
        "total_cost_usd": total,
        "total_cost_vnd": round(total * exchange_rate),
        "co2_emission_kg": round(emissions, 2),
        "co2_saved_vs_air_kg": round(max(0, air_emissions - emissions), 2),
    }


def configured_exchange_rate() -> float:
    raw_rate = os.environ.get("ECOLOGIX_USD_TO_VND", "25000")
    try:
        rate = float(raw_rate)
    except ValueError:
        return 25000
    return rate if math.isfinite(rate) and 0 < rate <= 1_000_000 else 25000


def order_exists(company_id: int, order_id: int) -> bool:
    return bool(execute_query("SELECT id FROM orders WHERE id = ? AND company_id = ?", (order_id, company_id)))


def create_shipment(company_id: int, request_fields: dict, quote: dict) -> dict:
    values = {"company_id": company_id, "shipment_code": f"INTL-{uuid4().hex.upper()}", **request_fields, **quote}
    placeholders = ", ".join("?" for _ in values)
    shipment_id = execute_insert(
        f"INSERT INTO international_shipments ({', '.join(values)}) VALUES ({placeholders})",
        tuple(values.values()),
    )
    return {"id": shipment_id, "shipment_code": values["shipment_code"], "customs_status": CUSTOMS_STATUSES[0], "is_reference_estimate": True, **quote}


def update_customs(company_id: int, shipment_id: int, status: str) -> bool:
    execute_update(
        "UPDATE international_shipments SET customs_status = ? WHERE company_id = ? AND id = ?",
        (status, company_id, shipment_id),
    )
    return bool(execute_query(
        "SELECT id FROM international_shipments WHERE company_id = ? AND id = ?", (company_id, shipment_id),
    ))
