N,M=map(int,input().split())
l=list(range(N+1))
for _ in range(M):
    a,b=map(int,input().split())
    l=l[:a]+l[a:b+1][::-1]+l[b+1:]
print(*l[1:])