from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Header, Request
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.db.session import get_db
from app.models.database import Analysis, User
from app.services.ml_service import ml_service
from app.services.text_extraction import extract_from_url, extract_from_file
from app.services.auth_service import decode_access_token
from app.core.limiter import limiter

router = APIRouter()


class AnalyzeRequest(BaseModel):
    text: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None


class AnalyzeResponse(BaseModel):
    id: int
    label: str
    confidence_score: float
    summary: str
    explanation: str
    entities: list
    sentiment: str
    source_info: dict
    input_type: str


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


@router.post("/analyze", response_model=AnalyzeResponse)
@limiter.limit("10/minute")
async def analyze(
    analyze_request: AnalyzeRequest,
    request: Request,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user)
):
    text = analyze_request.text
    title = analyze_request.title
    url = analyze_request.url
    input_type = "text"
    
    if url:
        try:
            extracted = extract_from_url(url)
            text = extracted['text']
            title = title or extracted['title']
            input_type = "url"
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to extract content from URL: {str(e)}"
            )
    
    if not text or len(text.strip()) < 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Text content is required and must be at least 10 characters"
        )
    
    if len(text) > 10000:
        text = text[:10000]
    
    analysis_result = ml_service.analyze_text(text, title)
    
    source_info = ml_service.check_source_credibility(url)
    
    analysis = Analysis(
        user_id=current_user.id if current_user else None,
        input_type=input_type,
        input_text=text[:1000],
        title=title,
        url=url,
        label=analysis_result['label'],
        confidence_score=analysis_result['confidence_score'],
        summary=analysis_result['summary'],
        explanation=analysis_result['explanation'],
        entities=analysis_result['entities'],
        sentiment=analysis_result['sentiment'],
        source_info=source_info
    )
    
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    
    return {
        "id": analysis.id,
        "label": analysis.label,
        "confidence_score": analysis.confidence_score,
        "summary": analysis.summary,
        "explanation": analysis.explanation,
        "entities": analysis.entities,
        "sentiment": analysis.sentiment,
        "source_info": analysis.source_info,
        "input_type": analysis.input_type
    }


@router.post("/analyze/upload", response_model=AnalyzeResponse)
@limiter.limit("10/minute")
async def analyze_file(
    request: Request,
    file: UploadFile = File(...),
    title: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user)
):
    if not file.filename.endswith('.txt'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only .txt files are supported"
        )
    
    try:
        content = await file.read()
        text = extract_from_file(content, file.filename)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to process file: {str(e)}"
        )
    
    if not text or len(text.strip()) < 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File content is too short"
        )
    
    if len(text) > 10000:
        text = text[:10000]
    
    analysis_result = ml_service.analyze_text(text, title)
    
    analysis = Analysis(
        user_id=current_user.id if current_user else None,
        input_type="file",
        input_text=text[:1000],
        title=title or file.filename,
        url=None,
        label=analysis_result['label'],
        confidence_score=analysis_result['confidence_score'],
        summary=analysis_result['summary'],
        explanation=analysis_result['explanation'],
        entities=analysis_result['entities'],
        sentiment=analysis_result['sentiment'],
        source_info={"status": "file_upload", "notes": "File upload analysis"}
    )
    
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    
    return {
        "id": analysis.id,
        "label": analysis.label,
        "confidence_score": analysis.confidence_score,
        "summary": analysis.summary,
        "explanation": analysis.explanation,
        "entities": analysis.entities,
        "sentiment": analysis.sentiment,
        "source_info": analysis.source_info,
        "input_type": analysis.input_type
    }
