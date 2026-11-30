n = int(input("Введите размер матрицы "))
a = []
for i in range(n):
    a.append(input(f"Введите {i} строку ").split())
print(a)