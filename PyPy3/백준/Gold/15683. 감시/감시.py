from itertools import product
from copy import deepcopy 

def tbl_update(tbl,s_y,s_x,dir):
    dy,dx = [-1,1,0,0],[0,0,-1,1]
    for d in dir:
        y,x=s_y,s_x
        while True:
            ny,nx=y+dy[d],x+dx[d]
            if 0<=ny<H and 0<=nx<W:
                if tbl[ny][nx]==6: break
                if tbl[ny][nx]==0:
                    tbl[ny][nx]='#'
                y,x=ny,nx
            else:
                break

dirs=[[],
    [[0],[1],[2],[3]],
    [[0,1],[0,1],[2,3],[2,3]],
    [[0,3],[1,2],[0,2],[1,3]],
    [[0,2,3],[1,2,3],[0,1,2],[0,1,3]],
    [[0,1,2,3],[0,1,2,3],[0,1,2,3],[0,1,2,3]]]

H,W=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(H)]
cctv=[]

for y in range(H):
    for x in range(W):
        if 1<=arr[y][x]<=5:
            cctv.append(((y,x),arr[y][x]))

ans= 99
for comb in product([0,1,2,3],repeat=len(cctv)):
    tbl = deepcopy(arr)
    for j,d in enumerate(comb):
        (y,x),id = cctv[j]
        tbl_update(tbl,y,x,dirs[id][d])
    
    blind=0
    for r in tbl:
        blind+=r.count(0)
    ans=min(ans,blind)
print(ans)