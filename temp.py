def calculate(x, y):
    z = (x * y)
    return z

a = float(float(input("What is the temp in Farienheit? ")) - float(32))
b = float(5 / 9)
c = calculate(a, b)

print(c)