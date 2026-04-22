N=int(input())
l=[input() for _ in range(N)]
ans=0
for y in range(N):
 F=set()
 for x in range(N):
  if x==y: continue
  if l[y][x]=='Y':
   if l[x][y]=='Y': F.add(x)
   for z in range(N):
    if z!=y and l[z][x]=='Y':
     F.add(z)
 ans=max(len(F),ans)
print(ans)