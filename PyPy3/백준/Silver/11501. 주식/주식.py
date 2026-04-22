import sys
input=sys.stdin.readline

for _ in range(int(input())):
    N=int(input())
    l=list(map(int,input().split()))
    t=[0]*N
    m=0
    for i in range(N-1,-1,-1):
        if m<l[i]:
            m=l[i]
        t[i]=m
    ans=0
    for i in range(N):
        ans += t[i]-l[i]
    print(ans)