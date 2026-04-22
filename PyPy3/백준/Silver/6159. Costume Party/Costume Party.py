from bisect import bisect_right as br

N,S=map(int,input().split())
arr=[int(input()) for _ in range(N)]
arr.sort()

ans=0
for i,v in enumerate(arr):
    r=br(arr,S-v,i+1)
    ans+=(r-(i+1))

print(ans)