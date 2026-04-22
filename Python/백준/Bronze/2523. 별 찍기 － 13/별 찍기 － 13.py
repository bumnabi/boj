N=int(input())
for R in [range(1,N+1),range(N-1,0,-1)]:
  for i in R:
    print(i*'*')