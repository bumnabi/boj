N=int(input())
ids=set()
ans=0
for _ in range(N):
  s=input()
  if s=='ENTER':
    ids=set()
    continue
  if s in ids: continue
  ids.add(s)
  ans+=1
print(ans)