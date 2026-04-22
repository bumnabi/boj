N=int(input())

ans_min=1000
ans=0
for _ in range(N):
    l=list(map(int,input().split()))
    samdae=sum(l)
    t=samdae-512
    if 512<=samdae and ans_min > t:
        ans_min=t
        ans=samdae

print(-1 if ans_min==1000 else ans)