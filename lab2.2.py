n = int(input("Введіть натуральне число n: "))
if n < 0:
    print("Будь ласка, введіть невід’ємне ціле число.")
else:
    result = 1
    for i in range(1, 2 * n, 2):
        result *= i
    print(f"Добуток перших {n} непарних чисел дорівнює: {result}")
