import os
import yaml
from typing import List, Optional
from ai_compiler.guideline_loader.models import Guideline, Organization, GuidelineFile

class GuidelineLoader:
    def __init__(self, profile_path: str):
        self.profile_path = profile_path

    def load_organization(self) -> Optional[Organization]:
        org_path = os.path.join(self.profile_path, "organization.yaml")
        if not os.path.exists(org_path):
            return None
        with open(org_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
            return Organization(**data)

    def load_all_guidelines(self) -> List[Guideline]:
        guidelines = []
        guidelines_dir = os.path.join(self.profile_path, "guidelines")
        if not os.path.exists(guidelines_dir):
            return guidelines
            
        for filename in os.listdir(guidelines_dir):
            if filename.endswith(".yaml") or filename.endswith(".yml"):
                filepath = os.path.join(guidelines_dir, filename)
                with open(filepath, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f)
                    if data and "guidelines" in data:
                        gf = GuidelineFile(**data)
                        guidelines.extend(gf.guidelines)
        return guidelines
