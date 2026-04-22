import sys
sys.setrecursionlimit(100000)

def read():
    return sys.stdin.readline().strip()

def find(u):
    if node[u] != u:
        node[u] = find(node[u])  # 경로 압축
    return node[u]

def union(u, v):
    a = find(u)
    b = find(v)

    # 랭크에 의한 결합
    if a != b:
        if rank[a] < rank[b]:
            node[a] = b
        elif rank[a] > rank[b]:
            node[b] = a
        else:
            node[b] = a
            rank[a] += 1  # 랭크가 같으면 하나의 트리의 랭크를 증가

if __name__ == '__main__':
    v, e = map(int, read().split())
    tree = []
    node = list(range(v + 1))
    rank = [0] * (v + 1)  # 각 노드의 랭크를 저장하는 배열

    for i in range(e):
        u, v, w = map(int, read().split())
        tree.append((w, u, v))

    tree.sort()
    ans = 0

    for w, u, v in tree:
        if find(u) != find(v):
            union(u, v)
            ans += w

    print(ans)
