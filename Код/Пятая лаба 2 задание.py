massi_gruzov = [[18, 22, 20], [21, 19, 23], [20, 20, 24]]
limit = 20
k = 0

for i in range(len(massi_gruzov)):
    for j in range(len(massi_gruzov[i])):
        if massi_gruzov[i][j] > limit:
            k += 1

print(f'В {k} рейсах масса грузов превышала {limit} тонн')