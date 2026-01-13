import pytest

from templater import Template

def test_replacement_order():
    t = Template.parse("{{greeting: str}}, {{name: str}}!")
    t = t.materialize_variable_types()
    assert t.unparse() == "{{greeting: str}}, {{name: str}}!"
    t = t.replace(greeting="Hello", name="World")
    assert t.unparse() == "Hello, World!"