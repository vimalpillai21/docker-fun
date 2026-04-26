n = 15

for i in range(n):
    value = ((n - (i + 1)) * " ") + (((2 * i) + 1) * "*")
    print(value)

for i in range(1, n):
    value = (i * " ") + (((2 * (n - i)) - 1) * "*")
    print(value)