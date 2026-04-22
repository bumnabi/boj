mii=lambda:map(int,input().split())
for _ in range(int(input())):
  N,M,K=mii()
  l=[*mii()]*2

  W=sum(l[:M])
  ans=int(W<K)
  if N!=M:
    for i in range(M,N+M-1):
      W += l[i]-l[i-M]
      ans+=int(W<K)
  print(ans)