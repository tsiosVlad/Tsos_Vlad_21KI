from decorators import show_type

@show_type
def add(a, b):
    return a + b

@show_type
def greet(name):
    return f"Привіт, {name}"

print(add(2, 3))        # <class 'int'> → 5
print(add(2.5, 1))      # <class 'float'> → 3.5
print(greet("Тарас"))   # <class 'str'> → Привіт, Тарас