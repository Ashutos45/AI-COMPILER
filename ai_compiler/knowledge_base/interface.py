from abc import ABC, abstractmethod
from typing import Dict, Optional
from ai_compiler.knowledge_base.models import KnowledgeBaseData, LegacyPattern, KBMetaData

class KnowledgeStore(ABC):
    @abstractmethod
    def load(self) -> Optional[KnowledgeBaseData]:
        pass
        
    @abstractmethod
    def save(self, data: KnowledgeBaseData) -> None:
        pass
        
    @abstractmethod
    def get_pattern(self, pattern_type: str) -> Optional[LegacyPattern]:
        pass
