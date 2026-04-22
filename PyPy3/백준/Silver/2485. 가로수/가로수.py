import sys 
from math import gcd
input=sys.stdin.readline

N=int(input())
l=[int(input()) for _ in range(N)]

a=l[1]-l[0]
for i in range(2,N):
    a=gcd(a,l[i]-l[i-1])

ans=0
for i in range(1,N):
    ans+=(l[i]-l[i-1])//a-1

print(ans)