n = int(input("Введите размер матрицы "))
a = []
for i in range(n):
    a.append(input(f"Введите {i + 1} строку ").split())
    print(a)

print(a)