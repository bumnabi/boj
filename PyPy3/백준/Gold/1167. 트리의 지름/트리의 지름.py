# 트리 지름 구하는 방법
# 임의의 노드에서 bfs 탐색을 한다
# 가장 먼거리의 node를 식별한다. 
# 해당 노드에서 다시 bfs 탐색을 하고 가장 먼거리를 구한다.
# 구해진 거리가 트리 지름!! 
from collections import deque

def bfs(start):
    visited=[False]*(N+1)

    Q=deque()
    Q.append((start,0))
    visited[start]=True

    rtn_node,max_dist=0,0
    while Q:
        node,dist=Q.popleft()

        #최대 거리를 구하고, 그때의 Node를 저장
        if dist > max_dist:
            max_dist=dist
            rtn_node=node

        for new_n,new_d in tree[node]:

            if not visited[new_n]:
                visited[new_n]=True 
                Q.append((new_n,dist+new_d))

    return (rtn_node,max_dist)

if __name__=='__main__':
    N=int(input())
    tree=[ [] for _ in range(N+1)]
    for _ in range(N):
        node,*arr=map(int, input().split())

        for i in range(0,len(arr)-1,2):
            tree[node].append((arr[i],arr[i+1]))

    # print(*tree,sep='\n')
    #가장 먼거리의 노드를 구한다. 
    node,_= bfs(1)
    #해당 노드에서 재탐색하여 트리지름을 구한다
    _,answer=bfs(node)
    print(answer)