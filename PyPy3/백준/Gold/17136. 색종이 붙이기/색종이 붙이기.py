import sys
input = sys.stdin.readline

# 입력
board = [list(map(int, input().split())) for _ in range(10)]

# 남은 색종이 개수
papers = [0, 5, 5, 5, 5, 5]

# 최소 사용 수 초기화
min_cnt = float('inf')

def can_attach(x, y, size):
    if x + size > 10 or y + size > 10:
        return False
    for i in range(x, x + size):
        for j in range(y, y + size):
            if board[i][j] != 1:
                return False
    return True

def attach(x, y, size, val):
    for i in range(x, x + size):
        for j in range(y, y + size):
            board[i][j] = val

def dfs(pos, used):
    global min_cnt

    if used >= min_cnt:
        return

    if pos == 100:
        min_cnt = used
        return

    x = pos // 10
    y = pos % 10

    if board[x][y] == 0:
        dfs(pos + 1, used)
        return

    for size in range(5, 0, -1):
        if papers[size] > 0 and can_attach(x, y, size):
            attach(x, y, size, 0)
            papers[size] -= 1
            dfs(pos + 1, used + 1)
            attach(x, y, size, 1)
            papers[size] += 1

dfs(0, 0)
print(min_cnt if min_cnt != float('inf') else -1)
