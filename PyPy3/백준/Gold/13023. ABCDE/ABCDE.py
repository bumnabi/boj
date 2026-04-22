#https://www.acmicpc.net/board/view/135400
#설명과 같이 여러 경로중 depth 5가 나오는 지 물어보는 문제이다.
#설명이 참 이상한데 문제만보고 이해하기 너무 힘들다.

#dfs 탐색
def dfs(node,depth,path):
    
    #print(node, depth, path)
    #depth가 5라면 bingo, 
    #path는 디버깅을 위한 정보이며 출력하면 어떤 경로로 이동했는지 알수 있다. 
    if depth==5:
        #print(path)
        return True 
    
    for i in arr[node]:
        if not visited[i]:
            path.append(i)
            visited[i]=True 
            #dfs 호출 : bingo라면 바로 return 
            if dfs(i,depth+1,path): return True
            path.pop()
            #다른 경로를 탐색해보기 위해 visited[] False
            visited[i]=False

    return False 

#input & init 
n,m=map(int,input().split())
arr=[[] for _ in range(n)]

for i in range(m):
    a,b=map(int,input().split())
    arr[a].append(b)
    arr[b].append(a)

#각 노드를 시작 노드로 하여 dfs 탐색을 해본다.
#한번이라도 bingo라면 중단하고 결과 출력
isfind=False
for i in range(n):
    visited=[0]*n
    visited[i]=True
    if dfs(i,1,[i]): 
        isfind=True 
        break

print(1 if isfind else 0)