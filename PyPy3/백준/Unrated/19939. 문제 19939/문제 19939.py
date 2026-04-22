N,K=map(int,input().split())
basket=list(range(1,K+1))

N-=sum(basket)

if N<0: 
  print(-1)
else:
  idx=K-1
  while N>0:
    basket[idx]+=1
    N-=1
    idx-=1
    if idx<0: idx=K-1
  print(basket[-1]-basket[0])