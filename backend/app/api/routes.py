from fastapi import APIRouter

from app.models.request_models import CodeRequest
from app.services.code_analyzer import analyze_code

router = APIRouter()


@router.get("/")
def home():

    return {
        "project": "CodePilot AI",
        "version": "1.0.0",
        "status": "Running Successfully"
    }


@router.get("/health")
def health():

    return {
        "status": "Healthy"
    }
@router.post("/analyze-code")
def analyze(request: CodeRequest):

    return analyze_code(
        request.code,
        request.language
    )