import sys
sys.setrecursionlimit(10000)

def dfs(graph, visited, node):
    for next_node in graph[node]:
        if not visited[next_node]:
            visited[next_node] = True
            dfs(graph, visited, next_node)

def main():
    input = sys.stdin.read
    data = input().split()
    
    N = int(data[0])
    M = int(data[1])
    bigger = [[] for _ in range(N)]  # i보다 가벼운 애들 (i > x)
    smaller = [[] for _ in range(N)] # i보다 무거운 애들 (x > i)

    idx = 2
    for _ in range(M):
        a = int(data[idx]) - 1
        b = int(data[idx + 1]) - 1
        bigger[a].append(b)
        smaller[b].append(a)
        idx += 2

    for i in range(N):
        visited_bigger = [False] * N
        visited_smaller = [False] * N

        dfs(bigger, visited_bigger, i)
        dfs(smaller, visited_smaller, i)

        count = 0
        for j in range(N):
            if i == j:
                continue
            if not (visited_bigger[j] or visited_smaller[j]):
                count += 1
        print(count)

if __name__ == "__main__":
    main()