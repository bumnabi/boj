#1520 내리막 길, 골드3
import sys
sys.setrecursionlimit(100000)
DEBUG=False 
h,w = map(int,input().split())

arr =[list(map(int,input().split())) for _ in range(h)]
visited=[ [-1 for _ in range(w)] for _ in range(h)]

def dfs(y,x):
    if y==h-1 and x==w-1: return 1 
    if visited[y][x]!=-1: return visited[y][x]

    ans=0
    dy=[-1,1,0,0]
    dx=[0,0,-1,1]
    for i in range(4):
        ny=y+dy[i]
        nx=x+dx[i]
        if 0<= ny <h and 0<=nx<w:
            if arr[ny][nx] < arr[y][x]:
                ans += dfs(ny,nx)

    visited[y][x]=ans
    if DEBUG: print( f'dfs({y},{x}) rtn {ans}')
    return ans

print(dfs(0,0))

if DEBUG:
    for i in visited:
        print(*i)