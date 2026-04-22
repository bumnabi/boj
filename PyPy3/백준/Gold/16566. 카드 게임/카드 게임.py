import sys
from bisect import bisect_right as br
# 정렬된 내 카드 배열에서 bisect_right로 첫 > x 위치를 찾고, 
# 이미 쓴 카드면 다음 살아있는 카드로 점프: 
# “다음 살아있는 인덱스” 관리를 유니온-파인드(DSU) 로 한다.

input=sys.stdin.readline
print=sys.stdout.write
mii=lambda:map(int,input().split())

def find(a):
    root=a
    while parent[root]!=root:
        root=parent[root]
    
    while parent[root]!=a:
        a,parent[a]=parent[a],root

    return root

def use_index(i):
    parent[i]=find(i+1)

N,M,K=mii()
cards=list(mii())
query=list(mii())

cards.sort()
parent=list(range(M+1)) # 각 카드의 idx를 부모정보로 초기화

ans=[]
for q in query:
    #bisect right로 q에 해당하는 카드의 idx를 찾는다
    x=br(cards,q)
    #해당 카드는 이미 사용되었을 수도 있기 때문에 parent의 정보를 구한다. 
    p=find(x)
    ans.append(str(cards[p]))
    use_index(p)
print('\n'.join(ans))