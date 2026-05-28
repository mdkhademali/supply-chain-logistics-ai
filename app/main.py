from fastapi import FastAPI
from app.routes.shipments import router as shipment_router
from app.routes.inventory import router as inventory_router

app = FastAPI(title="Supply Chain Logistics AI")

app.include_router(shipment_router)
app.include_router(inventory_router)

@app.get("/")
def home():
    return {"message": "Supply Chain Logistics AI Platform Running"}