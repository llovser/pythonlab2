from calculate import calculation

n = int(input("Введіть натуральне число n: "))
result = calculation(n)
print(f"Добуток непарних чисел від 1 до {2*n-1} дорівнює: {result}")