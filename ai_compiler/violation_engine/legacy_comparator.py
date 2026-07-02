import ast
import logging
from typing import List
from ai_compiler.violation_engine.models import Violation
from ai_compiler.knowledge_base.models import LegacyPattern
from ai_compiler.ast_engine.python_engine import PythonASTEngine

logger = logging.getLogger(__name__)

class LegacyComparator:
    def compare(self, file_path: str, tree: ast.Module, patterns: List[LegacyPattern], ast_engine: PythonASTEngine) -> List[Violation]:
        violations = []
        
        logging_pattern = next((p for p in patterns if p.pattern_type == "Structured Logging"), None)
        naming_pattern = next((p for p in patterns if p.pattern_type == "Naming Convention"), None)
        
        if logging_pattern and logging_pattern.coverage_percentage >= 0.5:
            # Check logging
            for node in ast.walk(tree):
                if isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name) and node.func.id == "print" and logging_pattern.value == "logger":
                        severity = "High" if logging_pattern.confidence == "Very High" else "Medium"
                        rep_example = logging_pattern.representative_examples[0].file_path if logging_pattern.representative_examples else "N/A"
                        
                        violations.append(Violation(
                            guideline_id="L-001",
                            category="Project Convention",
                            severity=severity,
                            file_name=file_path,
                            line_number=node.lineno,
                            title="Legacy Pattern Violation: Structured Logging",
                            violated_guideline_title=f"Structured Logging ({int(logging_pattern.coverage_percentage*100)}% Coverage)",
                            description="Used print() instead of the established structured logging.",
                            reason=f"Existing production services consistently use {logging_pattern.value}.",
                            recommended_fix=f"Replace print() with {logging_pattern.value}.",
                            example=f"Representative File: {rep_example}",
                            confidence_score=logging_pattern.coverage_percentage
                        ))

        if naming_pattern and naming_pattern.coverage_percentage >= 0.5:
            # Check naming
            functions = ast_engine.extract_functions(tree)
            for func in functions:
                if func.name.startswith("__") and func.name.endswith("__"):
                    continue
                is_snake = "_" in func.name and func.name.islower()
                is_camel = any(c.isupper() for c in func.name) and not func.name.isupper()
                
                violation_found = False
                if naming_pattern.value == "snake_case" and is_camel:
                    violation_found = True
                elif naming_pattern.value == "camelCase" and is_snake:
                    violation_found = True
                    
                if violation_found:
                    severity = "Medium" if naming_pattern.confidence == "Very High" else "Low"
                    rep_example = naming_pattern.representative_examples[0].file_path if naming_pattern.representative_examples else "N/A"
                    violations.append(Violation(
                        guideline_id="L-002",
                        category="Project Convention",
                        severity=severity,
                        file_name=file_path,
                        line_number=func.lineno,
                        title="Legacy Pattern Violation: Naming Convention",
                        violated_guideline_title=f"Naming Convention ({int(naming_pattern.coverage_percentage*100)}% Coverage)",
                        description=f"Function '{func.name}' violates the established {naming_pattern.value} naming convention.",
                        reason=f"The repository predominantly uses {naming_pattern.value} for functions.",
                        recommended_fix=f"Rename the function to follow {naming_pattern.value}.",
                        example=f"Representative File: {rep_example}",
                        confidence_score=naming_pattern.coverage_percentage
                    ))

        return violations
