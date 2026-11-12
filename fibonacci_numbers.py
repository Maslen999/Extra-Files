def fibonacci(l, m, n, x):
    if x == 0:
        return l
    else:
        l = m + n
        n = m
        m = l
        return fibonacci(l, m, n, x - 1)

a = input("Which fibonacci number do you want? ")
if not a:
    a = 0
else:
    a = int(a)
print(fibonacci(0, 1, 0, a))