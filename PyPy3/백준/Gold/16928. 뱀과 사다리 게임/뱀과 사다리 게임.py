#16928뱀 사다리 게임 구현 중... 생각 중.. 
from collections import deque 
def bfs():
    que=deque([1]) 
    visited[1]=True

    while que:

        n=que.popleft()

        for dice in range(1,7):
            nn=n+dice

            if 0<nn<=100 and not visited[nn]:
                if nn in ladder.keys():
                    nn=ladder[nn]
            
                if nn in snake.keys():
                    nn=snake[nn]

                if not visited[nn]:
                    que.append(nn)
                    visited[nn]=True
                    board[nn]=board[n]+1


if __name__== '__main__':

    n,m=map(int,input().split())
    board=[0]*101
    visited=[False]*101

    ladder={}
    snake={}

    for i in range(n):
        k,v=map(int,input().split())
        ladder[k]=v

    for j in range(m):
        k,v=map(int,input().split())
        snake[k]=v

    bfs()
    print(board[100])