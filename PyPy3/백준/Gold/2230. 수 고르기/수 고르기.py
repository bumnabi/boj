import sys
input=sys.stdin.readline

N,M=map(int,input().split())
arr=[int(input()) for _ in range(N)]
arr.sort()
l=r=0
ans=10**10
while True:
    if arr[r]-arr[l] >=M:
        l+=1
    else:
        r+=1
    if r>=N or l>=N: break
    if arr[r]-arr[l] >=M:
        ans=min(arr[r]-arr[l],ans)
print(ans)