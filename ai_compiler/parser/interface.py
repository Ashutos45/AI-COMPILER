from abc import ABC, abstractmethod
from typing import Any, List

class Node(ABC):
    pass

class ParserInterface(ABC):
    @abstractmethod
    def parse_file(self, file_path: str) -> Any:
        pass
