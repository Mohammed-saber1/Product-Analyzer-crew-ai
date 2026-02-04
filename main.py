from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routes.analysis import router as analysis_router
from core.database import connect_to_mongo, close_mongo_connection
import os

app = FastAPI(title="Professional Product Analyzer API")

# Serve reports as static files
os.makedirs("./assets/reports", exist_ok=True)
app.mount("/assets/reports", StaticFiles(directory="./assets/reports"), name="reports")

@app.on_event("startup")
async def startup_db_client():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_db_client():
    await close_mongo_connection()

app.include_router(analysis_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the Professional Product Analyzer API"}
