import sys
input = sys.stdin.readline

MOD = 10**9 + 7

class Node:
    def __init__(self):
        self.left = 1
        self.right = 1
        self.sz = 1
        self.ret = 1

N = int(input())
tree = [Node() for _ in range(N + 1)]

for i in range(1, N + 1):
    a, b = map(int, input().split())
    
    tree[i].ret = (tree[a].ret + tree[b].ret) % MOD
    tree[i].ret = (tree[i].ret + tree[a].right * tree[b].sz + tree[b].left * tree[a].sz - 1) % MOD

    tree[i].sz = (tree[a].sz + tree[b].sz) % MOD

    tree[i].left = (tree[a].left + tree[b].left + tree[b].sz - 1) % MOD
    tree[i].right = (tree[b].right + tree[a].right + tree[a].sz - 1) % MOD

    print(tree[i].ret)
