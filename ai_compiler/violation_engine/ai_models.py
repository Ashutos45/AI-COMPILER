from pydantic import BaseModel, Field
from typing import List

class AIReviewConclusion(BaseModel):
    decision: str = Field(..., description="The final decision regarding this violation (e.g., 'Confirm Violation', 'Dismiss as False Positive')")
    reasoning: str = Field(..., description="Detailed engineering reasoning for why this code violates standards and why it matters")
    evidence: str = Field(..., description="Specific evidence from the provided context (AST, static analysis) supporting the decision")
    referenced_guideline_ids: List[str] = Field(default_factory=list, description="List of guideline IDs relevant to this violation")
    referenced_legacy_examples: List[str] = Field(default_factory=list, description="List of legacy code paths demonstrating the correct implementation")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="The AI's confidence in this conclusion (0.0 to 1.0)")
    suggested_improvement: str = Field(..., description="Recommended improvement or alternative implementation")
