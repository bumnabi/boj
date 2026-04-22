import sys 
input=sys.stdin.readline

n,m=map(int,input().strip().split())
knowlist=set( input().strip().split()[1:])
party = [] 
for _ in range(m):
    attendant=set( input().strip().split()[1:])
    party.append(attendant)

for _ in range(m):
    for p in party:
        if p & knowlist:
            knowlist = knowlist.union(p)

# print(knowlist)
# print(party)
cnt=0
for p in party:
    if (p & knowlist):
        continue

    cnt+=1 

print(cnt)