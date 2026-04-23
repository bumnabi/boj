import sys
input=sys.stdin.readline
N,X=map(int,input().split())
ans=0
MOD=10**9+7
prev=1
for i in range(N):
    s=int(input())
    t=(prev*X*s)%MOD
    prev=(prev*X)%MOD
    ans=(ans+t)%MOD
print(ans)