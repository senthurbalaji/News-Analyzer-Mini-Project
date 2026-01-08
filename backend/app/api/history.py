from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime
from app.db.session import get_db
from app.models.database import Analysis, User
from app.services.auth_service import decode_access_token

router = APIRouter()


class AnalysisHistoryItem(BaseModel):
    id: int
    title: Optional[str]
    input_type: str
    label: str
    confidence_score: float
    created_at: datetime
    
    class Config:
        from_attributes = True


class HistoryStats(BaseModel):
    total_analyses: int
    fake_count: int
    real_count: int
    recent_analyses: List[AnalysisHistoryItem]


def get_current_user(authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Optional[User]:
    if not authorization:
        return None
    
    try:
        token = authorization.replace("Bearer ", "")
        payload = decode_access_token(token)
        if payload is None:
            return None
        
        user_id = int(payload.get("sub"))
        user = db.query(User).filter(User.id == user_id).first()
        return user
    except Exception:
        return None


@router.get("/history", response_model=HistoryStats)
def get_history(
    limit: int = 20,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    query = db.query(Analysis).filter(Analysis.user_id == current_user.id)
    
    total_analyses = query.count()
    fake_count = query.filter(Analysis.label == "fake").count()
    real_count = query.filter(Analysis.label == "real").count()
    
    recent = query.order_by(desc(Analysis.created_at)).limit(limit).all()
    
    return {
        "total_analyses": total_analyses,
        "fake_count": fake_count,
        "real_count": real_count,
        "recent_analyses": recent
    }


@router.get("/history/{analysis_id}")
def get_analysis_detail(
    analysis_id: int,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    analysis = db.query(Analysis).filter(Analysis.id == analysis_id).first()
    
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    if analysis.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this analysis")
    
    return {
        "id": analysis.id,
        "title": analysis.title,
        "input_type": analysis.input_type,
        "input_text": analysis.input_text,
        "url": analysis.url,
        "label": analysis.label,
        "confidence_score": analysis.confidence_score,
        "summary": analysis.summary,
        "explanation": analysis.explanation,
        "entities": analysis.entities,
        "sentiment": analysis.sentiment,
        "source_info": analysis.source_info,
        "created_at": analysis.created_at
    }
