def radder(l,T):
  for row in l:
    for i,v in enumerate(row):
      if v=='-':
        T[i],T[i+1]=T[i+1],T[i]

N=int(input())
M=int(input())
S=[chr(i) for i in range(65,65+N)]
E=list(input())
l=['']*M
q=0
for i in range(M):
    l[i]=input()
    if l[i][0]=='?':
        q=i 

radder(l[:q],S)
radder(l[q:][::-1],E)

A=''
for i in range(N-1):
  if S[i]==E[i]:
    A+='*'
  elif S[i]==E[i+1] and S[i+1]==E[i]:
    A+='-'
    S[i],S[i+1]=S[i+1],S[i]
  else:
    print('x'*(N-1))
    break
else:
  print(A)