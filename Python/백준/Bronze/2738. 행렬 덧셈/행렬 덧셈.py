mii=lambda:map(int,input().split())
H,W=mii()
A=[list(mii()) for _ in range(H)]
B=[list(mii()) for _ in range(H)]
C=[[A[y][x]+B[y][x]  for x in range(W)] for y in range(H)]
for r in C: 
  print(*r)