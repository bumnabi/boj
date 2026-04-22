ans=0
for i in input():
  if i=='B': ans+=2
  elif i in 'AabDdegOoPpQqR@':
    ans+=1

print(ans)