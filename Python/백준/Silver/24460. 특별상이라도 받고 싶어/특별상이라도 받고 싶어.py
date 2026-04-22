def solve(n,y,x):
  if n==2:
    l=[A[y][x],A[y+1][x],A[y][x+1],A[y+1][x+1]]
    l.sort()
    return l[1]
  else:
    n=n//2
    r1=solve(n,y,x)
    r2=solve(n,y,x+n)
    r3=solve(n,y+n,x)
    r4=solve(n,y+n,x+n)
    l=[r1,r2,r3,r4]
    l.sort()
    return l[1]

N=int(input())
if N==1:
    print(int(input()))
else:
    A=[list(map(int,input().split())) for _ in range(N)]
    print(solve(N,0,0))