#dfs 탐색 함수
#c : current num
#target : 목표 수
#depth : dfs 호출 깊이
#path : 호출경로 
def dfs(c,target,depth,path):
    global answer

    if c==target: 
        answer=min(answer,depth)
        if DEBUG: print(*path)
        return  
    elif c>target: return 

    # *2 연산
    if DEBUG: path.append(c*2)
    dfs(c*2,target,depth+1,path)
    if DEBUG: path.pop()
    
    # 1의 자리에 1을 추가하는 연산
    if DEBUG: path.append(c*10+1)
    dfs(c*10+1,target,depth+1,path)
    if DEBUG: path.pop()

    return 

#경로를 직접 출력하려면 DEBUG=True 로 설정
DEBUG=False
#입력
A,B=map(int,input().split())

answer=float('inf')
#dfs 탐색
dfs(A,B,1,[A])
if answer==float('inf'):
    print(-1)
else:
    print(answer)