#15649 N과 M (1), 실버3
import sys 
sdoku = []

for i in range(9):
    n=list(map(int, " ".join(input()).split()))
    sdoku.append(n)

def get_candidate_list(y,x):
    all = set([1,2,3,4,5,6,7,8,9])
    row = set()
    col = set()
    area = set()

    for i in range(9):
        row.add( sdoku[y][i] )
        col.add( sdoku[i][x] )

    area_x = x // 3
    area_y = y // 3 

    for ay in range(3):
        for ax in range(3):
            area.add(sdoku[area_y*3+ay][area_x*3+ax])

    candidate = list(all-row-col-area)
    #print(candidate)
    return candidate

def get_next_xy(x,y):
    nx = (x+1) % 9
    if nx==0:
        ny = y + 1 
    else:
        ny=y
    return (ny,nx)

def backtacking(y,x):
    
    #print( f'backtacking {y},{x}')
    if y >= 9:
        for row in sdoku:
            t=""
            for v in row:
                t+=str(v) 
            print(t)
        exit(0) 
    
    ny,nx = get_next_xy(x,y)

    if sdoku[y][x] != 0 :
        backtacking(ny,nx)
    else:
        candidate = get_candidate_list(y,x)

        for i in candidate:
            sdoku[y][x] = i
            backtacking(ny,nx)
            sdoku[y][x] = 0

backtacking(0,0)