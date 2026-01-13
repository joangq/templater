from copy import copy
from dataclasses import dataclass, field
from typing import Callable, Any
from .token import Token
from . import token
import re

@dataclass
class Template:
    raw: str = field(repr=False)
    tokens: list[Token]
    _registry: dict[str, list[int]] = field(
        default_factory=dict,
        repr=False,
        init=False,
    )

    @property
    def variables(self):
        yield from filter(
            lambda t: isinstance(t, token.Variable),
            self.tokens
        )

    @classmethod
    def parse(cls, text: str):
        if (not '{{' in text) or (not '}}' in text):
            return cls(text, [])
        
        tokens = []
        last_end = 0
        registry = dict()
        for match in re.finditer(token.variable.PATTERN, text):
            begin, end = match.span()
            name, maybe_type = match.groups()
            tokens.append(token.Text(text[last_end:begin]))
            tokens.append(token.Variable(
                name=name, 
                type_annotation=maybe_type)
            )
            registry.setdefault(name, []).append(len(tokens)-1)
            last_end = end

            continue
        
        tokens.append(token.Text(text[last_end:]))

        result = cls(text, tokens)
        result._registry = registry
        return result

    def unparse(self) -> str:
        return ''.join(map(token.unparse, self.tokens))
    
    def replace(
            self, 
            /, 
            substitutions: None|dict=None,
            *,
            serializer: None|Callable[[Any], str] = None,
            typecheck: bool = False,
            allow_extra: bool = True,
            allow_partial: bool = True,
            **more_substitutions
        ):
        """
        Template transformer, returns another instance of a Template
        with the variables beta-reduced using the substitutions map.
        
        :param self: Description
        :param substitutions: Description
        :type substitutions: dict
        :param more_substitutions: Description
        """
        cls = type(self)
        serializer = serializer or (lambda x: str(x))
        substitutions = substitutions or dict()
        substitutions = substitutions | more_substitutions

        n_variables = sum([1 for _ in self.variables])

        is_extra = len(substitutions) > n_variables
        is_partial = len(substitutions) < n_variables

        if is_extra and not allow_extra:
           raise ValueError('Extra values not allowed.')
        
        if is_partial and not allow_partial:
            raise ValueError('Partial template application not allowed.')
        
        NOT_SET = type('NotSet', (object, ), {})() # sentinel
        _registry = copy(self._registry)
        result = copy(self.tokens)
        remaining_substitutions = copy(substitutions)

        def should_continue():
            return (
                len(remaining_substitutions) > 0
                and
                len(_registry.keys()) > 0
            )

        while should_continue():
            name, indices = list(_registry.items())[0]
            value = remaining_substitutions.get(name, NOT_SET)
            
            if value is NOT_SET:
                continue

            for i in indices:
                result[i] = token.Value(value, serializer)
            
            del _registry[name]
            del remaining_substitutions[name]
        
        new_text = ''.join(map(token.unparse, result))
        result = cls(new_text, result)
        result._registry = _registry
        return result