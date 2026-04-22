def solve(i,cnt,data):
    if cnt==M: 
        print(*data)
        return
    for j in range(i+1,N+1):
        v[j]=True
        solve(j,cnt+1,data+[j])
        v[j]=False
    
N,M=map(int,input().split())
v=[False]*(N+1)
solve(0,0,[])