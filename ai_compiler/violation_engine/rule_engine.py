import ast
from typing import List
from ai_compiler.guideline_loader.models import Guideline
from ai_compiler.violation_engine.models import Violation
from ai_compiler.ast_engine.python_engine import PythonASTEngine

class DeterministicRuleEngine:
    def __init__(self, guidelines: List[Guideline]):
        self.guidelines = {g.id: g for g in guidelines}

    def analyze_file(self, file_path: str, tree: ast.Module, ast_engine: PythonASTEngine) -> List[Violation]:
        violations = []
        
        # Check G-001: Missing Docstrings
        if "G-001" in self.guidelines:
            g = self.guidelines["G-001"]
            functions = ast_engine.extract_functions(tree)
            for func in functions:
                if not ast.get_docstring(func):
                    # In python AST, if the function name doesn't start with '_', it's considered public
                    if not func.name.startswith('_'):
                        violations.append(
                            Violation(
                                guideline_id=g.id,
                                severity=g.severity,
                                category="Documentation",
                                file_name=file_path,
                                line_number=func.lineno,
                                description=f"Function '{func.name}' is missing a docstring.",
                                violated_guideline_title=g.title,
                                reason="Company standards require all public functions to include documentation.",
                                recommended_fix=g.recommended_fix,
                                example=g.example,
                                confidence_score=1.0
                            )
                        )
                        
        # Check G-002: Bare except clauses
        if "G-002" in self.guidelines:
            g = self.guidelines["G-002"]
            excepts = ast_engine.extract_try_excepts(tree)
            for exc in excepts:
                if exc.type is None:
                    violations.append(
                        Violation(
                            guideline_id=g.id,
                            severity=g.severity,
                            category="Error Handling",
                            file_name=file_path,
                            line_number=exc.lineno,
                            description="Bare except clause detected.",
                            violated_guideline_title=g.title,
                            reason="Catching all exceptions can mask critical errors and makes debugging harder.",
                            recommended_fix=g.recommended_fix,
                            example=g.example,
                            confidence_score=1.0
                        )
                    )
                    
        return violations
