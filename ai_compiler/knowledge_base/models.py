from pydantic import BaseModel
from typing import Dict, List, Optional

class LegacyExample(BaseModel):
    file_path: str
    snippet: str
    function_name: Optional[str] = None

class LegacyPattern(BaseModel):
    pattern_type: str  # e.g., "Structured Logging", "Naming Convention"
    value: str         # e.g., "logger.info()", "snake_case"
    frequency: int
    coverage_percentage: float
    confidence: str    # "Very High", "High", "Medium", "Low"
    representative_examples: List[LegacyExample]

class KBMetaData(BaseModel):
    repository_name: str
    commit_sha: str
    last_scan_time: str
    total_files: int
    total_functions: int
    guideline_version: str

class KnowledgeBaseData(BaseModel):
    metadata: KBMetaData
    patterns: Dict[str, LegacyPattern] # key can be "logging_style", "function_naming"
