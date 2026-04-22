mii=lambda:map(int,input().split())
N,K=mii();l=list(mii())
L=[j for j in range(N) if l[j]==1]
M=len(L)
if M<K: print(-1)
else:
  A=L[K-1]-L[0]+1
  for i in range(K,M):
    A=min(A,L[i]-L[i-K+1]+1)
  print(A)