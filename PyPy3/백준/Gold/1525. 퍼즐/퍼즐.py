from collections import deque

def bfs(start):
    goal = "123456780"
    visited = {start: 0}
    queue = deque([start])
    
    while queue:
        current = queue.popleft()
        if current == goal:
            return visited[current]
        
        idx = current.index("0")
        x, y = divmod(idx, 3)
        
        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < 3 and 0 <= ny < 3:
                nidx = nx * 3 + ny
                lst = list(current)
                lst[idx], lst[nidx] = lst[nidx], lst[idx]
                nxt = "".join(lst)
                if nxt not in visited:
                    visited[nxt] = visited[current] + 1
                    queue.append(nxt)
    return -1

# 입력
puzzle = ""
for _ in range(3):
    puzzle += ''.join(input().split())

print(bfs(puzzle))
