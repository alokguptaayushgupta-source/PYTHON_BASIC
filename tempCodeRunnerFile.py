grid = [[1,1,0,0],[0,0,1,0],[0,0,1,0],[0,0,0,1]]
m = len(grid)
n = len(grid[0])
row = [0] * m
col = [0] * n
for i in range(m):
    for j in range(n):
        if grid[i][j] == 1:
            row[i] += 1
            col[j] +=1
val = 0
for i in range(m):
    for j in range(n):
        if grid[i][j] == 1:
            if row[i] > 1 or col[j] > 1:
                val += 1
print(val)