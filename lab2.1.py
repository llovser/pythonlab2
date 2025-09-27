import math

alpha = float(input("Введіть значення кута α у градусах: "))

alpha_rad = math.radians(alpha)

z = math.cos(alpha_rad) + math.cos(2 * alpha_rad) + math.cos(6 * alpha_rad) + math.cos(7 * alpha_rad)

print(f"Значення z: {z}")
