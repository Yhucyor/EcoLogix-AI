"""Vehicles & Fleet Management Routes."""
from typing import Annotated, Any, Dict, Literal
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field, StringConstraints

from backend.dependencies import get_current_user, require_roles
from backend.services.vehicle_service import (
    add_vehicle,
    delete_vehicle,
    get_coloading_company_id,
    get_coloading_offers,
    get_vehicles_with_stats,
    update_vehicle,
    update_vehicle_coloading,
)

router = APIRouter(prefix="/api/vehicles", tags=["Vehicles"])


class VehicleReq(BaseModel):
    plate_number: str = ""
    vehicle_name: str
    vehicle_type: str = "Tải nhẹ đô thị"
    max_load_kg: float = 1500.0
    fuel_type: str = "Diesel"
    fuel_consumption_per_100km: float = 11.5
    operational_cost_per_km: float = 3800.0
    status: str = "Available"


LocationText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=255)]


class ColoadingReq(BaseModel):
    model_config = ConfigDict(extra="forbid")

    coloading_mode: Literal["DISABLED", "BACKHAUL_EMPTY", "PARTIAL_LOAD"]
    current_load_kg: float | None = Field(default=None, ge=0, allow_inf_nan=False)
    origin_location: LocationText | None = None
    dest_location: LocationText | None = None
    coload_rate_per_ton_km: float | None = Field(default=None, gt=0, allow_inf_nan=False)


def _require_coloading_company(user: Dict[str, Any]) -> int:
    if user.get("is_demo_fallback"):
        raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để sử dụng ghép chuyến.")
    company_id = get_coloading_company_id(user["id"])
    if company_id is None:
        raise HTTPException(status_code=403, detail="Tài khoản chưa thuộc doanh nghiệp nào.")
    return company_id


@router.get("")
def api_vehicles(user: Dict[str, Any] = Depends(get_current_user)):
    company_id = user.get("company_id") or 1
    return {"vehicles": get_vehicles_with_stats(company_id=company_id)}


@router.get("/coloading/offers")
def api_coloading_offers(user: Dict[str, Any] = Depends(get_current_user)):
    return {"offers": get_coloading_offers(_require_coloading_company(user))}


@router.post("")
def api_add_vehicle(req: VehicleReq, user: Dict[str, Any] = Depends(require_roles("Admin", "Manager", "Dispatcher"))):
    company_id = user.get("company_id") or 1
    ok, msg = add_vehicle(
        req.plate_number,
        req.vehicle_name,
        req.vehicle_type,
        req.max_load_kg,
        req.fuel_type,
        req.fuel_consumption_per_100km,
        req.operational_cost_per_km,
        company_id=company_id,
        user_id=user["id"],
    )
    if not ok:
        raise HTTPException(status_code=400, detail=msg)
    return {"ok": True, "message": msg}


@router.put("/{vehicle_id}")
def api_update_vehicle(vehicle_id: int, req: VehicleReq, user: Dict[str, Any] = Depends(require_roles("Admin", "Manager", "Dispatcher"))):
    company_id = user.get("company_id") or 1
    ok, msg = update_vehicle(
        vehicle_id,
        req.vehicle_name,
        req.vehicle_type,
        req.max_load_kg,
        req.fuel_type,
        req.fuel_consumption_per_100km,
        req.operational_cost_per_km,
        req.status,
        company_id=company_id,
        user_id=user["id"],
    )
    if not ok:
        raise HTTPException(status_code=400, detail=msg)
    return {"ok": True, "message": msg}


@router.patch("/{vehicle_id}/coloading")
def api_update_vehicle_coloading(
    vehicle_id: int,
    req: ColoadingReq,
    user: Dict[str, Any] = Depends(require_roles("Admin", "Manager", "Dispatcher")),
):
    company_id = _require_coloading_company(user)
    try:
        vehicle = update_vehicle_coloading(vehicle_id, company_id, user["id"], **req.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    if vehicle is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy phương tiện.")
    return {"ok": True, "message": "Đã cập nhật chế độ ghép chuyến.", "vehicle": vehicle}


@router.delete("/{vehicle_id}")
def api_delete_vehicle(vehicle_id: int, user: Dict[str, Any] = Depends(require_roles("Admin", "Manager"))):
    company_id = user.get("company_id") or 1
    ok, msg = delete_vehicle(vehicle_id, company_id=company_id, user_id=user["id"])
    if not ok:
        raise HTTPException(status_code=400, detail=msg)
    return {"ok": True, "message": msg}

