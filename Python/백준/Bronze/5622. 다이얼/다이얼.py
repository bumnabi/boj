az=['','','','ABC','DEF','GHI','JKL','MNO','PQRS','TUV','WXYZ']
ans=0
S=input()
for s in S:
  for i in range(3,len(az)):
    if s in az[i]:
      ans+=i
      break

print(ans)