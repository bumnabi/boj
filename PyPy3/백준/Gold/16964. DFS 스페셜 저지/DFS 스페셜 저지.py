#주어진 vertex를 탐색한다. 
def dfs(cur_vertex):
    global cur_idx
    if cur_idx==N: 
        return True 

    #vertex에 입력값 arr[cur_idx] 값이 자식이면 
    #모든 자식 노드를 탐색할 동안 반복
    while arr[cur_idx] in graph[cur_vertex]:
        next_vertex=arr[cur_idx]
        # cur_idx 값을 증가 : cur_idx에 해당하는 부모가 확인되었으므로, 
        # 다음 입력값 확인하기 위해 +1 
        cur_idx+=1
        # 다음 vertex 탐색하고 True가 아니면,자식 노드들중에 arr[cur_idx] 값의 적절한 부모가 없는 상황이다.
        # 그러면 cur_vertex가 arr[cur_idx] 값의 부모가 되는지 판단해보고 부모가 아니라면,
        # return 하여 상위단에서 탐색해본다.
        if dfs(next_vertex): 
            return True
    return False 

#입력 및 초기화 
N=int(input())
graph=[[] for i in range(N+1)]
for _ in range(1,N):
    a,b=map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)
arr=list(map(int,input().split()))

#dfs탐색 및 결과 출력
cur_idx=1
if arr[0]==1:
    print(1 if dfs(1) else 0)
else:
    print(0)