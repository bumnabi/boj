from collections import deque
def bfs(N):
    v=[[False]*(N+1) for _ in range(N+1)]
    Q=deque()
    Q.append((1,0,0))
    while Q:

        screen,clipbd,cnt=Q.popleft()

        if screen==N:
            return cnt 
        
        if screen != clipbd and not v[screen][screen]:
            v[screen][screen]=True
            Q.append((screen,screen,cnt+1))
        
        if screen+clipbd <=N and not v[screen+clipbd][clipbd]:
            v[screen+clipbd][clipbd]=True
            Q.append((screen+clipbd,clipbd,cnt+1))
        
        if screen-1 != 0 and not v[screen-1][clipbd]:
            v[screen-1][clipbd]=True
            Q.append((screen-1,clipbd,cnt+1))

    return False

N=int(input())
print(bfs(N))