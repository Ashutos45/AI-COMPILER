from typing import Dict, Any
from ai_compiler.violation_engine.models import Violation
from ai_compiler.violation_engine.ai_models import AIReviewConclusion

class LocalReasoningEngine:
    def __init__(self):
        # Predefined decision templates based on category
        self.impact_matrix = {
            "Security": {
                "business_impact": "Credential Exposure / Compliance Risk",
                "security_impact": "High Risk of Unauthorized Access",
                "maintainability": "N/A"
            },
            "Maintainability": {
                "business_impact": "Higher Long-Term Maintenance Cost",
                "security_impact": "Low",
                "maintainability": "Reduced Readability and Developer Velocity"
            },
            "Error Handling": {
                "business_impact": "Masked Critical Application Failures",
                "security_impact": "Medium (Unpredictable States)",
                "maintainability": "Difficult Debugging"
            },
            "Project Convention": {
                "business_impact": "Inconsistent Codebase / Reduced Team Productivity",
                "security_impact": "Low",
                "maintainability": "Breaks Repository Patterns"
            }
        }
    
    def reason(self, violation: Violation) -> AIReviewConclusion:
        """
        Deterministically generate Engineering Manager Commentary without an LLM.
        """
        # 1. Determine Confidence
        confidence = violation.confidence_score
        
        # Adjust confidence based on severity
        if violation.severity.lower() in ["critical", "high"]:
            confidence = min(1.0, confidence + 0.05)
            decision = "Mandatory Fix Required"
        elif violation.severity.lower() == "medium":
            decision = "Warning: Refactor Suggested"
        else:
            decision = "Note: Consider Improvement"
            
        # 2. Extract Impacts
        impacts = self.impact_matrix.get(violation.category, {
            "business_impact": "Potential Technical Debt",
            "security_impact": "Unknown",
            "maintainability": "Potential Code Smell"
        })
        
        # 3. Build Deterministic Explanations
        reasoning = []
        if violation.category == "Project Convention":
            # Extract coverage from title if present (e.g. "Structured Logging (94% Coverage)")
            coverage_match = "established project convention"
            if "% Coverage" in violation.violated_guideline_title:
                coverage_match = violation.violated_guideline_title
            reasoning.append(f"This project consistently adheres to {coverage_match}.")
            reasoning.append(f"This implementation deviates from the legacy baseline. {violation.reason}")
        else:
            reasoning.append(f"This code violates the '{violation.violated_guideline_title}' guideline.")
            reasoning.append(violation.reason)
            
        reasoning.append(f"\nBusiness Impact: {impacts['business_impact']}")
        reasoning.append(f"Security Impact: {impacts['security_impact']}")
        reasoning.append(f"Maintainability: {impacts['maintainability']}")
        
        return AIReviewConclusion(
            decision=decision,
            reasoning="\n".join(reasoning),
            evidence=f"File: {violation.file_name} at Line: {violation.line_number}",
            referenced_guideline_ids=[violation.guideline_id],
            referenced_legacy_examples=[violation.example.replace("Representative File: ", "")] if "Representative" in violation.example else [],
            confidence_score=round(confidence, 2),
            suggested_improvement=violation.recommended_fix or "Align with organization standards."
        )
