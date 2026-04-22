from collections import Counter

N=int(input())
trash=[input() for _ in range(N)]
c=list(map(int,input().split()))
cost={}

for i,key in enumerate('PCVSGF'):
    cost[key]=c[i]
cost['O']=int(input())

ans=0
for t in trash:
    cnt=Counter(t)
    if len(cnt)==1:
        item,l=cnt.most_common(1)[0]
        ans+=min( cost[item]*l, cost['O']*l)
    else:
        ans+=cost['O']*len(t)
print(ans)