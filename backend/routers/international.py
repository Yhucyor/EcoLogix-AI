"""International shipment and reference quote endpoints."""
from typing import Annotated, Literal, Self

from fastapi import APIRouter, Depends, HTTPException, Path
from pydantic import BaseModel, ConfigDict, Field, model_validator

from backend.dependencies import get_current_user, require_roles
from backend.services import international_service as international

router = APIRouter(prefix="/api/international", tags=["International"])
shipment_writer = require_roles("Admin", "Manager", "Dispatcher")


ID = Annotated[int, Field(gt=0, le=2147483647)]


class QuoteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    origin_hub_id: ID
    destination_hub_id: ID
    cargo_weight_tons: float = Field(gt=0, le=1_000_000)
    cargo_volume_cbm: float = Field(default=20, gt=0, le=1_000_000)
    cargo_value_usd: float = Field(default=25_000, ge=0, le=1_000_000_000)
    incoterm: Literal["EXW", "FOB", "CIF", "DAP", "DDP"] = "FOB"
    hs_code: str = Field(default="8471.30", pattern=r"^[0-9]{4}(?:\.[0-9]{2}(?:\.[0-9]{2})?|[0-9]{2}(?:[0-9]{2})?)?$")

    @model_validator(mode="after")
    def check_distinct_hubs(self) -> Self:
        if self.origin_hub_id == self.destination_hub_id:
            raise ValueError("Cảng đi và cảng đến phải khác nhau.")
        return self


class ShipmentRequest(QuoteRequest):
    order_id: ID | None = None
    transport_mode: Literal["SEA_FCL", "SEA_LCL", "RAIL_CROSS_BORDER", "ROAD_CROSS_BORDER", "AIR_CARGO"]


class CustomsRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    customs_status: Literal["DECLARATION_READY", "IN_CUSTOMS", "CLEARED", "IN_TRANSIT", "ARRIVED"]


@router.get("/overview")
def overview(user: dict = Depends(get_current_user)):
    return international.get_overview(company_for(user))


@router.post("/quote-compare")
def compare_quotes(request: QuoteRequest, user: dict = Depends(get_current_user)):
    company_for(user)
    origin, destination = resolve_hubs(request)
    return {"quotes": [
        quote(request, origin, destination, mode) for mode in international.MODES if mode != "SEA_LCL"
    ], "is_reference_estimate": True}


@router.post("/shipments", status_code=201)
def create_shipment(request: ShipmentRequest, user: dict = Depends(shipment_writer)):
    company_id = company_for(user)
    if request.order_id and not international.order_exists(company_id, request.order_id):
        raise HTTPException(404, "Không tìm thấy đơn hàng.")
    origin, destination = resolve_hubs(request)
    return international.create_shipment(
        company_id, request.model_dump(), quote(request, origin, destination, request.transport_mode),
    )


@router.patch("/shipments/{shipment_id}/customs")
def update_customs(shipment_id: Annotated[int, Path(gt=0, le=2147483647)], request: CustomsRequest, user: dict = Depends(shipment_writer)):
    if not international.update_customs(company_for(user), shipment_id, request.customs_status):
        raise HTTPException(404, "Không tìm thấy vận đơn.")
    return {"id": shipment_id, "customs_status": request.customs_status}


def resolve_hubs(request: QuoteRequest) -> tuple[dict, dict]:
    hubs = international.get_hubs(request.origin_hub_id, request.destination_hub_id)
    if len(hubs) != 2:
        raise HTTPException(404, "Không tìm thấy cảng đi hoặc cảng đến.")
    return hubs[request.origin_hub_id], hubs[request.destination_hub_id]


def quote(request: QuoteRequest, origin: dict, destination: dict, mode: str) -> dict:
    return international.build_quote(
        origin, destination, mode, request.incoterm, request.hs_code, request.cargo_weight_tons, request.cargo_value_usd,
        exchange_rate=international.configured_exchange_rate(),
    )


def company_for(user: dict) -> int:
    if not user.get("has_company") or not user.get("company_id"):
        raise HTTPException(403, "Tài khoản chưa thuộc công ty.")
    return user["company_id"]
