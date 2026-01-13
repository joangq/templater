from dataclasses import dataclass
from .token import _TokenBase
from typing import override

@dataclass
class Text(_TokenBase):
    text: str

    @override
    def unparse(self) -> str:
        return self.text