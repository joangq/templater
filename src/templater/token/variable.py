from dataclasses import dataclass, field
from typing import Any, Iterable, override
import re
from .token import _TokenBase

TYPE_ANNOTATION_PATTERN = r'([a-z-A-Z0-9]+)(?:\s*:\s*([a-zA-Z0-9]+))?'
PATTERN = '{{'+ TYPE_ANNOTATION_PATTERN +'}}'

@dataclass
class Variable(_TokenBase):
    name: str
    type_annotation: None|str
    type_object: type = field(default=Any)

    @override
    def unparse(self) -> str:
        string = '{{'
        string += self.name
        string += f': {self.type_object.__name__}'
        string += '}}'
        return string