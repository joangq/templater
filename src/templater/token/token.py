from abc import ABC, abstractmethod

class _TokenBase(ABC):
    @abstractmethod
    def unparse(self) -> str: ...