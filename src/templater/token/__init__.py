from .text import Text
from .variable import Variable
from .value import Value

type Token = Text | Variable | Value

def unparse(token: Token) -> str:
    return token.unparse()