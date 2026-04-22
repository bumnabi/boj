#bfs 탐색 회수를 줄이도록 구현
#한번의 탐색으로 next fish를 결정한다!

from collections import deque
class NextFish:
    def __init__(self,v):
        self.time,self.y,self.x=v[0],v[1],v[2]

def bfs(start_y,start_x,size):
    dy,dx=[-1,1,0,0],[0,0,-1,1]
    visited=[[0]*N for _ in range(N)]

    q = deque()
    q.append( (start_y,start_x,0) )

    candidate = []
    while q:
        y,x,time=q.popleft()
        for i in range(4):
            ny, nx = y+dy[i], x + dx[i]

            if 0<=ny<N and 0<=nx<N and visited[ny][nx]==0 and arr[ny][nx] <= size:
                visited[ny][nx] = 1
                q.append( (ny,nx,time+1))
                if 0 < arr[ny][nx] < size:
                    candidate.append((time+1,ny,nx))
    candidate.sort()
    return NextFish(candidate[0]) if candidate else candidate

def solution(shark_y,shark_x):
    answer=0
    shark_size=2
    eat_cnt=0
    arr[shark_y][shark_x]=-1
    visit_no=-2 
    
    while True:
        next=bfs(shark_y,shark_x,shark_size)
        if not next: break
        arr[next.y][next.x]=visit_no
        visit_no-=1

        shark_y,shark_x=next.y,next.x
        eat_cnt +=1 
        if eat_cnt==shark_size:
            eat_cnt=0
            shark_size+=1
        answer+=next.time

    print(answer)
    #print(*arr,sep='\n') #방문순서 확인 : -1부터

if __name__=='__main__':
    N=int(input())
    arr=[list(map(int,input().split())) for _ in range(N)]

    for y in range(N):
        for x in range(N):
            if arr[y][x]==9:
                start_y,start_x=y,x

    solution(start_y,start_x)