N=int(input())
ids=set(['ChongChong'])
for _ in range(N):
  a,b=input().split()
  if a in ids or b in ids:
    ids.add(a)
    ids.add(b)

print(len(ids))