"""Company-scoped order recommendations and feedback."""
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Path, Query
from pydantic import BaseModel, ConfigDict, Field

from backend.dependencies import get_current_user, require_roles
from backend.services import recommendation_service as recommendations

router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])


ID = Annotated[int, Field(gt=0, le=2147483647)]


class Feedback(BaseModel):
    model_config = ConfigDict(extra="forbid")

    customer_id: ID
    product_id: ID
    suggested_quantity: int = Field(gt=0, le=2147483647)
    algorithm_type: Literal["CUSTOMER_AFFINITY", "MARKET_BASKET", "REGIONAL_TREND"]
    confidence_score: float = Field(ge=0, le=100)


class NewImportApplyReq(BaseModel):
    sku: str
    name: str
    category: str = "Tiêu dùng nhanh"
    unit: str = "Thùng"
    unit_price: float = Field(gt=0)
    weight_kg: float = Field(default=10.0, gt=0)
    min_stock: int = Field(default=40, ge=1)
    max_stock: int = Field(default=300, ge=1)
    initial_quantity: int = Field(default=60, ge=1)
    warehouse_id: int | None = None
    confidence_score: float = Field(default=90.0, ge=0, le=100)


@router.get("/new-imports")
def new_import_recommendations(user: dict = Depends(get_current_user)):
    company_id = company_for(user)
    return recommendations.recommend_new_imports(company_id)


@router.post("/new-imports/import", status_code=201)
def apply_new_import_recommendation(req: NewImportApplyReq, user: dict = Depends(require_roles("Admin", "Manager", "Dispatcher"))):
    company_id = company_for(user)
    ok, msg, data = recommendations.import_recommended_new_product(company_id, user["id"], req.model_dump())
    if not ok:
        raise HTTPException(status_code=400, detail=msg)
    return {"ok": True, "message": msg, "imported_product": data}


@router.get("/customer/{customer_id}")
def customer_recommendations(customer_id: Annotated[int, Path(gt=0, le=2147483647)], user: dict = Depends(get_current_user)):
    company_id = company_for(user)
    customer = recommendations.get_customer(company_id, customer_id)
    if customer is None:
        raise HTTPException(404, "Không tìm thấy khách hàng.")
    return {"recommendations": recommendations.recommend_for_customer(company_id, customer)}


@router.get("/cross-sell")
def cross_sell(
    product_id: Annotated[int, Query(gt=0, le=2147483647)],
    customer_id: Annotated[int, Query(gt=0, le=2147483647)],
    user: dict = Depends(get_current_user),
):
    company_id = company_for(user)
    customer = recommendations.get_customer(company_id, customer_id)
    if customer is None or not recommendations.get_product(company_id, product_id):
        raise HTTPException(404, "Không tìm thấy khách hàng hoặc sản phẩm.")
    return {"recommendations": recommendations.recommend_cross_sell(company_id, customer, product_id)}


@router.post("/feedback", status_code=201)
def accept_recommendation(feedback: Feedback, user: dict = Depends(require_roles("Admin", "Manager", "Dispatcher"))):
    if not recommendations.record_feedback(
        company_for(user), feedback.customer_id, feedback.product_id,
        feedback.suggested_quantity, feedback.algorithm_type, feedback.confidence_score,
    ):
        raise HTTPException(404, "Không tìm thấy khách hàng hoặc sản phẩm.")
    return {"ok": True}


def company_for(user: dict) -> int:
    if not user.get("has_company") or not user.get("company_id"):
        raise HTTPException(403, "Tài khoản chưa thuộc công ty.")
    return user["company_id"]
