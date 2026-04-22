h,w=map(int,input().split())
arr=[input() for _ in range(h)]
dp=[[-1]*w for _ in range(h)]

for y in range(h):
    for x in range(w):
        if arr[y][x]=='c':
            dp[y][x]=0
        elif x>=1 and arr[y][x]=='.' and dp[y][x-1]!=-1:
            dp[y][x]=dp[y][x-1]+1

for r in dp:
    print(*r)