N=int(input())
for _ in range(N):
    M=int(input())
    l=list(map(int,input().split()))
    print((max(l)-min(l))*2)