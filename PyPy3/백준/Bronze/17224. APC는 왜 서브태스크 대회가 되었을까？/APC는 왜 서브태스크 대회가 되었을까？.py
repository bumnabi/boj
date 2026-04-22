N,L,K=map(int,input().split())
arr1=[]
arr2=[]

for i in range(N):
  a,b=map(int,input().split())
  if b<=L:
    arr1.append(b)
  else:
    arr2.append(a)
arr1.sort()
arr2.sort()

ans=0
for i in range(K):
  if arr1:
    arr1.pop()
    ans+=140
  elif arr2[0] <= L:
    ans+=100
    arr2.pop(0)

print(ans)