import sys
sys.setrecursionlimit(100000)

#순환선인지 지선인지 판단하는 함수
#return 값 설명 :
# 0이면 순환선 - 순환선까지 거리로 재활용 하기 위해서 0을 return 
# 1이면 지선 
def dfs_in_in_loop(start_s,cur_s,depth):
    #탐색시작역과 현재역이 같으면 순환선
    if start_s==cur_s and depth>=3:
        return 0
    
    #순환역 조건이 아닌 재방문은 무시한다. (A->B->A 경우 길이가 짧다) 
    if visited[cur_s]: return 1
    #재방문이 아닌경우 dfs탐색
    visited[cur_s]=True 

    #현재 역으로 부터 다음역을 dfs 탐색 
    for next in station[cur_s]:
        if dfs_in_in_loop(start_s,next,depth+1)==0: 
            return 0

    return 1

#순환선까지의 최소 거리를 구하는 함수
def dfs_distance_to_loop(cur_sta,depth):
    #현재 역이 순환선이면 return 거리
    if distanc_to_loop[cur_sta]==0:
        return depth 
    
    #현재 역으로 부터 연결된 최소 순환선까지의 거리를 구한다.
    rtn=10**10
    for next in station[cur_sta]:
        if not visited[next]:
            visited[next]=True
            temp=dfs_distance_to_loop(next,depth+1)
            rtn=min(rtn,temp)

    return rtn

#입력 및 초기화 
N=int(input())
station=[[] for _ in range(N+1)]
distanc_to_loop=[False]*(N+1)

for _ in range(N):
    a,b=map(int,input().split())
    station[a].append(b)
    station[b].append(a)

#각 노선이 순환선인지 여부를 구한다
for i in range(1,N+1):
    visited=[0]*(N+1)
    distanc_to_loop[i]=dfs_in_in_loop(i,i,0)

#지선인경우 순환선까지의 거리를 구한다. 
for i in range(1,N+1):
    if distanc_to_loop[i] != 0:
        visited=[0]*(N+1)
        visited[i]=True
        distanc_to_loop[i]=dfs_distance_to_loop(i,0)

#결과 출력
print(*distanc_to_loop[1:])