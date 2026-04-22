# from collections import deque

# def bfs(y,x):
#     v=[[10**10]*W for _ in range(H)]
#     v[y][x]=0
#     q=deque([(y,x,0,-1,-1,0)])

#     dy,dx=[-1,1,0,0],[0,0,-1,1]
#     path=[(y,x,-1)]
#     path_idx=1
#     rtn_path=[]
#     while q:
#         y,x,dist,dir,p_idx,cur_idx=q.popleft()
#         # print('bfs : ',(y,x),dist,dir)
#         if not (0<=y<H and 0<=x<W):
#             # print('Exit',(y,x),dist,dir)
            
#             idx=p_idx
#             cur_path=[]
#             while idx!=-1:
#                 y,x,idx=path[idx]
#                 # print('>>',(y,x),idx)
#                 if arr[y][x]=='#':
#                     cur_path.append((y,x))
#             rtn_path.append(cur_path)
#             continue

        
#         for i in range(4):
#             ny,nx=y+dy[i],x+dx[i]
#             if 0<=ny<H and 0<=nx<W:
#                 if arr[ny][nx] != '*':
#                     dist2=dist
#                     if arr[ny][nx]=='#':
#                         dist2+=1
#                     if v[ny][nx]>dist2:
#                         q.append((ny,nx,dist2,i,cur_idx,path_idx))
#                         path.append((ny,nx,cur_idx))
#                         path_idx+=1
#                         v[ny][nx]=dist2
#             else:
#                 q.append((ny,nx,dist,i,cur_idx,path_idx))
#                 path.append((ny,nx,cur_idx))
#                 path_idx+=1

#     return rtn_path

# N=int(input())
# for i in range(N):
#     H,W=map(int,input().split())
#     arr=[input() for _ in range(H)]
#     start=[]

#     for y in range(H):
#         for x in range(W):
#             if arr[y][x]=='$':
#                 start.append((y,x))
    
#     # print('start',start)
#     exit_path=[]
#     for (y,x) in start:
#         exit_path.append( bfs(y,x) )

#     # print('>>>',path[0])
#     # print('>>>',path[1])
#     ans=10**10
#     for p1 in exit_path[0]:
#         for p2 in exit_path[1]:
#             ans=min( ans, len(set(p1) | set(p2)))
#             # print( set(p1)|set(p2) , len(set(p1) | set(p2)) )
#             # print(set(p1),set(p2))
#     print(ans)
import sys
from collections import deque
input = sys.stdin.readline

INF = 10**4

def zero_one_bfs(sr, sc, grid, H, W):
    dist = [[INF]*W for _ in range(H)]
    dq = deque()
    dist[sr][sc] = 0
    dq.append((sr, sc))
    while dq:
        r, c = dq.popleft()
        d = dist[r][c]
        for dr, dc in ((-1,0),(1,0),(0,-1),(0,1)):
            nr, nc = r+dr, c+dc
            if not (0 <= nr < H and 0 <= nc < W): 
                continue
            if grid[nr][nc] == '*':  # 벽은 불가
                continue
            # 문이면 비용 1, 아니면 비용 0
            w = 1 if grid[nr][nc] == '#' else 0
            nd = d + w
            if nd < dist[nr][nc]:
                dist[nr][nc] = nd
                if w == 0:
                    dq.appendleft((nr, nc))
                else:
                    dq.append((nr, nc))
    return dist

T = int(input())
for _ in range(T):
    h, w = map(int, input().split())
    raw = [list(input().strip()) for _ in range(h)]

    # 바깥을 다니기 쉽게 상하좌우로 빈칸 패딩
    H, W = h+2, w+2
    grid = [['.']*W for __ in range(H)]
    prisoners = []
    for i in range(h):
        for j in range(w):
            ch = raw[i][j]
            grid[i+1][j+1] = ch
            if ch == '$':
                prisoners.append((i+1, j+1))
                grid[i+1][j+1] = '.'  # 시작점은 빈칸으로 취급

    # 3번의 0-1 BFS
    d_out = zero_one_bfs(0, 0, grid, H, W)                 # 바깥(0,0)
    d_p1  = zero_one_bfs(prisoners[0][0], prisoners[0][1], grid, H, W)
    d_p2  = zero_one_bfs(prisoners[1][0], prisoners[1][1], grid, H, W)

    ans = INF
    for i in range(H):
        for j in range(W):
            if grid[i][j] == '*':
                continue
            # 세 비용 합
            s = d_out[i][j] + d_p1[i][j] + d_p2[i][j]
            if s >= INF:
                continue
            # 문 칸이면 과금 2회 빼기
            if grid[i][j] == '#':
                s -= 2
            if s < ans:
                ans = s
        # print()
    print(ans)
