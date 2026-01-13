from dataclasses import dataclass
from typing import Any, Callable
from .token import _TokenBase
from typing import override

@dataclass
class Value[T](_TokenBase):
    value: T
    serializer: Callable[[T], str]

    @override
    def unparse(self) -> str:
        return self.serializer(self.value)