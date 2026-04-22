def get(n):
  rtn=[1]
  for i in range(2,int(n**0.5+1)):
    if n%i==0:
      rtn.append(i)
      rtn.append(n//i)
  rtn.sort()
  return rtn if sum(rtn)==n else []

while True:
  n=int(input())
  if n==-1: break
  a=get(n)
  if a:
    t='1'
    for i in a[1:]:
      t=t + ' + ' + str(i)
    print(n,'=',t)
  else:
    print(n,'is NOT perfect.')