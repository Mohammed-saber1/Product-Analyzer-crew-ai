from fastapi import APIRouter, HTTPException, BackgroundTasks
from models.schemas import AnalysisRequest
from models.mongo_models import AnalysisSession
from services.agent_service import agent_service
from services.report_service import report_service
from core.database import db
import uuid
from datetime import datetime

router = APIRouter()

async def run_analysis_task(session_id: str, request: AnalysisRequest):
    try:
        # Update status to processing
        await db.db["sessions"].update_one(
            {"_id": session_id},
            {"$set": {"status": "processing", "updated_at": datetime.utcnow()}}
        )

        # Run CrewAI analysis
        result = agent_service.run_analysis(request)
        
        # In a real scenario, we'd extract the actual JSON and HTML from the CrewAI result
        # For now, we simulate the completion
        
        await db.db["sessions"].update_one(
            {"_id": session_id},
            {
                "$set": {
                    "status": "completed",
                    "updated_at": datetime.utcnow(),
                    "report_url": f"/assets/reports/latest_report.html" # Placeholder
                }
            }
        )
    except Exception as e:
        await db.db["sessions"].update_one(
            {"_id": session_id},
            {"$set": {"status": "failed", "error": str(e), "updated_at": datetime.utcnow()}}
        )

@router.post("/analyze")
async def start_analysis(request: AnalysisRequest, background_tasks: BackgroundTasks):
    session_id = str(uuid.uuid4())
    
    session = {
        "_id": session_id,
        "product_name": request.product_name,
        "status": "pending",
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    await db.db["sessions"].insert_one(session)
    
    background_tasks.add_task(run_analysis_task, session_id, request)
    
    return {"session_id": session_id, "status": "pending"}

@router.get("/status/{session_id}")
async def get_status(session_id: str):
    session = await db.db["sessions"].find_one({"_id": session_id})
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session
