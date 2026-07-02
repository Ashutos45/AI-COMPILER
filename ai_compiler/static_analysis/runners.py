import subprocess
import json
import logging
from typing import List
from ai_compiler.violation_engine.models import Violation

logger = logging.getLogger(__name__)

class BanditRunner:
    def run(self, target_path: str) -> List[Violation]:
        violations = []
        try:
            logger.info(f"Running Bandit on {target_path}")
            result = subprocess.run(
                ["bandit", "-r", target_path, "-f", "json"],
                capture_output=True,
                text=True
            )
            # Bandit returns 1 if issues are found, which is fine
            if result.stdout:
                data = json.loads(result.stdout)
                for issue in data.get("results", []):
                    violations.append(
                        Violation(
                            guideline_id=issue.get("test_id", "B-UNKNOWN"),
                            category="Security",
                            title=issue.get("test_name", "Bandit Finding"),
                            description=issue.get("issue_text", ""),
                            severity=issue.get("issue_severity", "LOW").capitalize(),
                            file_name=issue.get("filename", ""),
                            line_number=issue.get("line_number", 0),
                            violated_guideline_title=issue.get("test_name", ""),
                            reason="Bandit static security analysis finding.",
                            recommended_fix="Review and address the security finding.",
                            example="",
                            confidence_score=issue.get("issue_confidence", "LOW")
                        )
                    )
        except Exception as e:
            logger.error(f"Bandit failed: {e}")
        return violations

class SemgrepRunner:
    def run(self, target_path: str) -> List[Violation]:
        violations = []
        try:
            logger.info(f"Running Semgrep on {target_path}")
            # Ensure semgrep is run with specific lightweight rules for performance
            result = subprocess.run(
                ["semgrep", "scan", "--config=auto", "--json", target_path],
                capture_output=True,
                text=True
            )
            if result.stdout:
                try:
                    data = json.loads(result.stdout)
                    for issue in data.get("results", []):
                        violations.append(
                            Violation(
                                guideline_id=issue.get("check_id", "SEMGREP"),
                                category="Security/Quality",
                                title="Semgrep Finding",
                                description=issue.get("extra", {}).get("message", ""),
                                severity=issue.get("extra", {}).get("severity", "INFO").capitalize(),
                                file_name=issue.get("path", ""),
                                line_number=issue.get("start", {}).get("line", 0),
                                violated_guideline_title="Semgrep Static Analysis",
                                reason="Identified by Semgrep rules engine.",
                                recommended_fix="Follow standard secure coding practices.",
                                example=issue.get("extra", {}).get("lines", ""),
                                confidence_score="HIGH"
                            )
                        )
                except json.JSONDecodeError:
                    logger.error("Failed to parse Semgrep JSON output")
        except Exception as e:
            logger.error(f"Semgrep failed: {e}")
        return violations
