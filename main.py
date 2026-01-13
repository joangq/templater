from templater import Template

t = Template.parse("¡{{g: Greeting}}, {{name}}!")
print(t)
print(t.unparse())
print()

t = t.replace(g="Hello")
print(t)
print(t.unparse())
print()

t = t.replace(name="World")
print(t)
print(t.unparse())
print()