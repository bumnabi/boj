MAX=15
dp = [ [0]*MAX for _ in range(MAX)]
for y in range(MAX):
    for x in range(MAX):
        if x==0 or y==0:
            dp[y][x]=1 
        else:
            dp[y][x]=dp[y-1][x]+dp[y][x-1]

H,W,K=map(int, input().split())
if K==0:
    x1,y1=W-1,H-1
    x2=y2=0
else:
    x1,y1=(K-1)%W,(K-1)//W
    x2,y2=W-x1-1,H-y1-1

print( dp[y1][x1]*dp[y2][x2] )