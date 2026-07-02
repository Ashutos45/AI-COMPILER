import pytest
from ai_compiler.reasoning_engine.engine import LocalReasoningEngine
from ai_compiler.violation_engine.models import Violation

def test_reasoning_engine_security():
    engine = LocalReasoningEngine()
    violation = Violation(
        guideline_id="G-001",
        title="Security Test",
        severity="High",
        category="Security",
        file_name="test.py",
        line_number=1,
        description="Found hardcoded password",
        violated_guideline_title="No Secrets",
        reason="Password in plaintext",
        recommended_fix="Use env var",
        example="N/A",
        confidence_score=0.9
    )
    
    conclusion = engine.reason(violation)
    
    assert conclusion.decision == "Mandatory Fix Required"
    assert "Credential Exposure" in conclusion.reasoning
    assert conclusion.confidence_score == 0.95

def test_reasoning_engine_convention():
    engine = LocalReasoningEngine()
    violation = Violation(
        guideline_id="L-001",
        title="Legacy Violation",
        severity="Medium",
        category="Project Convention",
        file_name="test.py",
        line_number=1,
        description="Used print",
        violated_guideline_title="Logging (95% Coverage)",
        reason="Repo uses logger",
        recommended_fix="Use logger",
        example="Representative File: utils.py",
        confidence_score=0.8
    )
    
    conclusion = engine.reason(violation)
    
    assert conclusion.decision == "Warning: Refactor Suggested"
    assert "Inconsistent Codebase" in conclusion.reasoning
    assert "Logging (95% Coverage)" in conclusion.reasoning
    assert "utils.py" in conclusion.referenced_legacy_examples
