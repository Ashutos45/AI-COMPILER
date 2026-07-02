import os
import json
import logging
from typing import Optional
from ai_compiler.knowledge_base.interface import KnowledgeStore
from ai_compiler.knowledge_base.models import KnowledgeBaseData, LegacyPattern, KBMetaData

logger = logging.getLogger(__name__)

class LocalJsonKnowledgeStore(KnowledgeStore):
    def __init__(self, directory: str = ".ai_compiler"):
        self.directory = directory
        self.kb_file = os.path.join(self.directory, "knowledge_base.json")
        self.meta_file = os.path.join(self.directory, "metadata.json")
        self.data: Optional[KnowledgeBaseData] = None

    def load(self) -> Optional[KnowledgeBaseData]:
        if not os.path.exists(self.kb_file) or not os.path.exists(self.meta_file):
            return None
            
        try:
            with open(self.meta_file, "r", encoding="utf-8") as f:
                metadata = KBMetaData(**json.load(f))
            with open(self.kb_file, "r", encoding="utf-8") as f:
                patterns_raw = json.load(f)
                patterns = {k: LegacyPattern(**v) for k, v in patterns_raw.items()}
                
            self.data = KnowledgeBaseData(metadata=metadata, patterns=patterns)
            return self.data
        except Exception as e:
            logger.error(f"Failed to load Knowledge Base: {e}")
            return None

    def save(self, data: KnowledgeBaseData) -> None:
        os.makedirs(self.directory, exist_ok=True)
        try:
            with open(self.meta_file, "w", encoding="utf-8") as f:
                json.dump(data.metadata.model_dump(), f, indent=4)
                
            with open(self.kb_file, "w", encoding="utf-8") as f:
                json.dump({k: v.model_dump() for k, v in data.patterns.items()}, f, indent=4)
                
            self.data = data
            logger.info("Knowledge Base saved successfully.")
        except Exception as e:
            logger.error(f"Failed to save Knowledge Base: {e}")

    def get_pattern(self, pattern_type: str) -> Optional[LegacyPattern]:
        if self.data is None:
            self.load()
        if self.data:
            return self.data.patterns.get(pattern_type)
        return None
