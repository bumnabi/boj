#dfs 함수
#idx : 무게추 idx ( 넣거나, 안넣거나, 반대편에 넣거나)
#w : 현재 무게
def dfs(idx,w):

    if (idx,w) in visited: return 
    visited[(idx,w)]=True
    dp[w]=1
    if idx<N:
        dfs(idx+1,w+weight[idx-1])
        dfs(idx+1,w)
        dfs(idx+1,abs(w-weight[idx-1]))

#입력
N=int(input())
weight=list(map(int,input().split()))

M=int(input())
query=list(map(int,input().split()))

#dp 선언
dp=[0]*40001
visited= {}
#dfs 호출
dfs(0,0)

#정답 출력
ans=[]
for q in query:
    ans.append('Y' if dp[q] else 'N')

print(*ans)