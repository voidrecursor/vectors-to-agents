name = "Python"
year = 1991
version = 3.11
is_fun = True

print(name, year, version, is_fun)
print(type(name), type(year), type(version), type(is_fun))

age = 2026 - year
print(f"{name} is {age} years old")

a, b = 10, 20
a, b = b, a
print(a, b)
