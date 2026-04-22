from collections import defaultdict
import sys
from collections import deque
from math import comb 

def dfs(start):

    Q = deque()
    order=[start]
    Q.append(start)

    while Q:
        node=Q.popleft()
        for child in tree[node]:
            if parent[node] == child: continue
            parent[child]=node
            Q.append(child)
            order.append(child)

    for i in order[::-1]:
        for child in tree[i]:
            if parent[i]==child: continue
            child_cnt[i] += child_cnt[child]


if __name__=='__main__':
    tree=defaultdict(list)
    R=sys.stdin.readline
    N=int(R())
    for _ in range(N-1):
        a,b=map(int,R().split())
        tree[a].append(b)
        tree[b].append(a)

    child_cnt=[0]+[1]*N
    parent=[0]*(N+1)

    dfs(1)

    ans=0
    all_case=comb(N,2)
    for cnt in child_cnt[2:]:
        nochild = N-cnt
        ans += all_case-comb(nochild,2)
    print(ans)