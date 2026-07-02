from pydantic import BaseModel
from typing import Optional
from ai_compiler.violation_engine.ai_models import AIReviewConclusion

class Violation(BaseModel):
    guideline_id: str
    title: Optional[str] = None
    severity: str
    category: str
    file_name: str
    line_number: int
    description: str
    violated_guideline_title: str
    reason: str
    recommended_fix: str
    example: str
    confidence_score: float
    ai_commentary: Optional[AIReviewConclusion] = None
