tbl = [[0]*30 for _ in range(30)]

for i in range(15):
    tbl[15][i] = 1
    tbl[i][15] = 1*16
    tbl[15][15+i] = 1*16*16
    tbl[15+i][15] = 1*16*16*15
tbl[15][15]=0
for row in tbl:
    print(*row)