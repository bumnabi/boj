#2667 단지번호붙이기,실버1

#전역변수 선언
DEBUG = False
dy = (-1,1,0,0)
dx = (0,0,-1,1)
answer = []

#값 입력
n =int(input())
arr = []
visited = [ [0]*n for _ in range(n)]

for i in range(n):
    arr.append(list(input()))

#dfs 탐색 - return 값은 연결된 단지의 수
def dfs(y,x):
    count = 1
    if DEBUG: print(y,x) 

    visited[y][x] = True

    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]

        if 0<=nx<n and 0 <= ny <n:
            if not visited[ny][nx] and arr[ny][nx] == '1':
                count += dfs(ny,nx)

    return count 

#모든 좌표를 기준으로 dfs 탐색
for y in range(n):
    for x in range(n):
        #해당 좌표가 아직 방문하지 않은 집이면,dfs탐색 (리턴값은 단지의 연결된 집 수)
        if not visited[y][x] and arr[y][x] == '1':
            answer.append( dfs(y,x) )

#정렬 후 결과 출력
answer.sort()
print(len(answer))
for i in answer:
    print(i)