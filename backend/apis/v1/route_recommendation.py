import logging

from fastapi import APIRouter, Depends, HTTPException

from core.oauth import get_current_admin
from core.rag_agent import run_rag
from schemas.recommendation import (
    RecommendationRequest,
    RecommendationResponse,
)


logger = logging.getLogger(__name__)

router = APIRouter(
    dependencies=[Depends(get_current_admin)]
)


@router.post("", response_model=RecommendationResponse)
def recommend(body: RecommendationRequest):
    try:
        return run_rag(
            query=body.query,
            start_date=body.start_date,
            end_date=body.end_date,
            required_skill_ids=body.required_skill_ids,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc
    except Exception as exc:
        logger.exception("Employee RAG recommendation failed")
        raise HTTPException(
            status_code=503,
            detail="Recommendation service failed. Check backend logs and Ollama.",
        ) from exc