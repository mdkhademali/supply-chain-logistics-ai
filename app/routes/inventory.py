from fastapi import APIRouter
import pandas as pd

router = APIRouter(prefix="/inventory", tags=["Inventory"])

inventory = [
    {"product": "Rice", "stock": 450},
    {"product": "Wheat", "stock": 320},
    {"product": "Oil", "stock": 150},
]

@router.get("/")
def get_inventory():
    return inventory