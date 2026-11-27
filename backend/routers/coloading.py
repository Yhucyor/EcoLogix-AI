"""REST API for the B2B co-loading and backhaul marketplace."""

from contextlib import asynccontextmanager
from decimal import Decimal
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import AfterValidator, BaseModel, ConfigDict, Field, StringConstraints

from backend.database.migrations_dev2 import bind_demo_listings
from backend.dependencies import get_optional_user, require_roles
from backend.services import coloading_service as service


@asynccontextmanager
async def _lifespan(_app):
    bind_demo_listings()
    yield


router = APIRouter(prefix="/api/coloading", tags=["Co-loading"], lifespan=_lifespan)

RecordId = Annotated[int, Field(gt=0, le=2_147_483_647)]
Location = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=255)]
Latitude = Annotated[float, Field(ge=-90, le=90, allow_inf_nan=False)]
Longitude = Annotated[float, Field(ge=-180, le=180, allow_inf_nan=False)]
Weight = Annotated[Decimal, Field(gt=0, max_digits=12, decimal_places=3, allow_inf_nan=False)]
TimeWindow = Annotated[str, StringConstraints(max_length=64), AfterValidator(service.normalize_window)]


class ListingIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vehicle_id: RecordId | None = None
    plate_number: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=64)] | None = None
    vehicle_type: Location | None = None
    fuel_type: Literal["Diesel", "Electric"] = "Diesel"
    trip_mode: Literal["BACKHAUL_EMPTY", "PARTIAL_LOAD"] = "BACKHAUL_EMPTY"
    origin_name: Location
    origin_lat: Latitude
    origin_lng: Longitude
    dest_name: Location
    dest_lat: Latitude
    dest_lng: Longitude
    max_load_kg: Weight
    available_load_kg: Weight
    departure_window: TimeWindow = "13:00 - 17:00"
    rate_per_ton_km: float = Field(default=11000, gt=0, le=1_000_000_000, allow_inf_nan=False)
    discount_pct: float = Field(default=35.0, ge=0, le=100, allow_inf_nan=False)


class RequestIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    cargo_description: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]
    weight_kg: Weight
    pickup_name: Location
    pickup_lat: Latitude
    pickup_lng: Longitude
    dropoff_name: Location
    dropoff_lat: Latitude
    dropoff_lng: Longitude
    time_window: TimeWindow = "13:30 - 16:30"
    standalone_cost_vnd: float | None = Field(default=None, gt=0, le=10**15, allow_inf_nan=False)
    offered_coload_fee_vnd: float | None = Field(default=None, ge=0, le=10**15, allow_inf_nan=False)


class AcceptMatchIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    listing_id: RecordId
    request_id: RecordId


def _company(user=Depends(get_optional_user)):
    if user is None:
        raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để sử dụng ghép chuyến.")
    company = service.get_company_for_user(user["id"]) if user.get("has_company") else None
    if company is None:
        raise HTTPException(status_code=403, detail="Tài khoản chưa thuộc doanh nghiệp nào.")
    return company


require_write_role = Depends(require_roles("Admin", "Manager", "Dispatcher"))


@router.get("/marketplace")
def marketplace(company=Depends(_company)):
    return service.get_marketplace(company["id"])


@router.get("/recommend-matches", dependencies=[Depends(_company)])
def recommend_matches(listing_id: Annotated[RecordId, Query()]):
    try:
        return {"listing_id": listing_id, "recommendations": service.recommend_matches(listing_id)}
    except service.ColoadNotFound as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/listings", status_code=201, dependencies=[require_write_role])
def create_listing(body: ListingIn, company=Depends(_company)):
    try:
        return service.create_listing(company, body.model_dump())
    except service.ColoadNotFound as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/requests", status_code=201, dependencies=[require_write_role])
def create_request(body: RequestIn, company=Depends(_company)):
    try:
        return service.create_request(company, body.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/accept-match", dependencies=[require_write_role])
def accept_match(body: AcceptMatchIn, company=Depends(_company)):
    try:
        return service.accept_match(company["id"], body.listing_id, body.request_id)
    except service.ColoadNotFound as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except service.ColoadConflict as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
