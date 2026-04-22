def candidate_list(y,x):
    all = set([1,2,3,4,5,6,7,8,9])
    used = set()

    for i in range(9):
        used.add( sdoku[y][i] )
        used.add( sdoku[i][x] )

    area_x = x // 3
    area_y = y // 3 
    for ay in range(3):
        for ax in range(3):
            used.add(sdoku[area_y*3+ay][area_x*3+ax])
    return list(all-used)

def backtacking(n):
    if n==len(z_list):
        for row in sdoku: print(*row)
        exit(0) 

    y,x=z_list[n]
    for i in candidate_list(y,x):
        sdoku[y][x] = i
        backtacking(n+1)
        sdoku[y][x] = 0

sdoku = [list(map(int,input().split())) for _ in range(9)]
z_list=[(y,x) for y in range(9) for x in range(9) if sdoku[y][x]==0]

backtacking(0)