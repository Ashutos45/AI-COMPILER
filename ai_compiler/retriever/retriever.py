import ast
from typing import List
from ai_compiler.knowledge_base.interface import KnowledgeStore
from ai_compiler.knowledge_base.models import LegacyPattern

class KnowledgeRetriever:
    def __init__(self, store: KnowledgeStore):
        self.store = store

    def retrieve_patterns(self) -> List[LegacyPattern]:
        # In a real vector DB, this would use AST similarity.
        # For Phase 3 deterministic, we just return all dominant patterns.
        patterns = []
        if self.store.data:
            for p in self.store.data.patterns.values():
                patterns.append(p)
        return patterns
