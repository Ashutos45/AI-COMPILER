from typing import List
from pydantic import BaseModel, Field

class Guideline(BaseModel):
    id: str
    category: str
    title: str
    description: str
    severity: str
    rule: str = ""
    example: str = ""
    recommended_fix: str = ""
    owner: str = "Engineering"
    version: str = "1.0.0"

class GuidelineFile(BaseModel):
    guidelines: List[Guideline]

class Organization(BaseModel):
    name: str
    description: str
    version: str
