import json
from typing import List, Dict
from datetime import datetime
from pydantic import BaseModel
from ai_compiler.violation_engine.models import Violation

class ReportMetadata(BaseModel):
    project_name: str
    repository: str
    guideline_version: str
    scan_time: str
    files_scanned: int
    total_violations: int
    severity_summary: Dict[str, int]
    pass_fail_status: str
    review_duration: str
    review_version: str
    overall_recommendation: str

class ReportGenerator:
    def generate_json(self, violations: List[Violation], metadata: ReportMetadata) -> str:
        data = {
            "metadata": metadata.model_dump(),
            "violations": [v.model_dump() for v in violations]
        }
        return json.dumps(data, indent=4)

    def generate_markdown(self, violations: List[Violation], metadata: ReportMetadata) -> str:
        lines = ["## AI Compiler Report\n"]
        lines.append(f"**Project Name:** {metadata.project_name}")
        lines.append(f"**Repository:** {metadata.repository}")
        lines.append(f"**Guideline Version:** {metadata.guideline_version}")
        lines.append(f"**Scan Time:** {metadata.scan_time}")
        lines.append(f"**Files Scanned:** {metadata.files_scanned}")
        lines.append(f"**Total Violations:** {metadata.total_violations}")
        lines.append(f"**Severity Summary:** {json.dumps(metadata.severity_summary)}")
        lines.append(f"**Status:** [{metadata.pass_fail_status}]")
        lines.append(f"**Review Duration:** {metadata.review_duration}")
        lines.append(f"**Review Version:** {metadata.review_version}")
        lines.append(f"\n### Overall Recommendation\n**{metadata.overall_recommendation}**\n")
        
        if not violations:
            lines.append("No violations found.\n")
            return "\n".join(lines)
            
        for v in violations:
            lines.append("---")
            header = f"### {v.guideline_id}: {v.title}" if v.title else f"### {v.guideline_id}: {v.violated_guideline_title}"
            lines.append(header)
            lines.append(f"- **Severity:** {v.severity}")
            lines.append(f"- **Category:** {v.category}")
            lines.append(f"- **File:** `{v.file_name}` (Line {v.line_number})")
            if v.title:
                lines.append(f"- **Violated Pattern:** {v.violated_guideline_title}")
            lines.append(f"- **Description:** {v.description}")
            lines.append(f"- **Reason:** {v.reason}")
            lines.append(f"- **Recommended Fix:** {v.recommended_fix}")
            if "Representative" in v.example:
                lines.append(f"- **Example:** {v.example}")
            else:
                lines.append(f"- **Example:**\n```python\n{v.example}\n```")
            lines.append(f"- **Confidence:** {v.confidence_score}")
            
            if v.ai_commentary:
                lines.append("\n#### Engineering Manager Commentary")
                lines.append(f"> **Decision:** {v.ai_commentary.decision}")
                lines.append(f"> **Reasoning:** {v.ai_commentary.reasoning}")
                lines.append(f"> **Evidence:** {v.ai_commentary.evidence}")
                lines.append(f"> **Suggested Improvement:** {v.ai_commentary.suggested_improvement}")
                lines.append(f"> **AI Confidence:** {v.ai_commentary.confidence_score}")
                
            lines.append("\n")
            
        return "\n".join(lines)
