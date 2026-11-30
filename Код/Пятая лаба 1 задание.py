a = [[1, 2, 3], 
     [4, 5 , 6], 
     [7, 8, 9]]
min = a[0][len(a) - 1]
for i in range(len(a)):
    for j in range(len(a)):
        if i >= len(a) / 2 and i >= j:
            if a[i][j] < min:
                a[i][j] = min
print(f'Минимальное значение {min}')