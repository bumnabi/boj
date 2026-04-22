import sys
sys.setrecursionlimit(10000)
input = sys.stdin.readline

R, C = map(int, input().split())
grid = [list(input().strip()) for _ in range(R)]
visited = [[0] * C for _ in range(R)]

# 탐색 우선순위: 오른쪽 위, 오른쪽, 오른쪽 아래 (그리디 핵심)
dr = (-1, 0, 1)

def dfs(r, c):

    visited[r][c] = 1
    # 오른쪽 끝에 도달하면 성공
    if c == C - 1:
        return True
    nc = c + 1
    for d in dr:
        nr = r + d
        if 0 <= nr < R and 0 <= nc < C:
            if not visited[nr][nc] and grid[nr][nc] != 'x':
                if dfs(nr, nc):
                    return True
    return False

ans = 0
for r in range(R):
    if grid[r][0] != 'x':
        if dfs(r, 0):
            #print(*visited,sep='\n')
            #print('='*20)
            ans += 1

print(ans)