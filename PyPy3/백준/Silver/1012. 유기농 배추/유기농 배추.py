import sys
sys.setrecursionlimit(100000)

DEBUG=False
def dfs(field,y,x):
    if not (0<=x<w and 0<=y<h): return 0
    if field[y][x] in [0,2]: return 0

    ans=1
    field[y][x]=2
    ans+=dfs(field,y-1,x)
    ans+=dfs(field,y+1,x)
    ans+=dfs(field,y,x-1)
    ans+=dfs(field,y,x+1)
    return ans

n = int(input())
for i in range(n):
    w,h,cnt = map(int,input().split())
    
    field = [[0]*w for _ in range(h)]
    for _ in range(cnt):
        x,y=map(int,input().split())
        field[y][x]=1
    
    if DEBUG:
        for i in field:
            print('>',*i)

    ans=0
    for y in range(h):
        for x in range(w):
            rtn = dfs(field,y,x)
            if DEBUG and rtn: print('--',y,x,rtn)
            ans += 1 if rtn else 0

    print(ans)