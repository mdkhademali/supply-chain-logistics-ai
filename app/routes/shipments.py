from fastapi import APIRouter
import random

router = APIRouter(prefix="/shipments", tags=["Shipments"])

shipments = [
    {"id": 1, "origin": "Dhaka", "destination": "Rajshahi", "status": "In Transit"},
    {"id": 2, "origin": "Chittagong", "destination": "Khulna", "status": "Delivered"},
]

@router.get("/")
def get_shipments():
    return shipments

@router.get("/kpi")
def shipment_kpi():
    return {
        "on_time_delivery": round(random.uniform(80, 99), 2),
        "avg_delivery_time_hours": round(random.uniform(10, 48), 2),
    }