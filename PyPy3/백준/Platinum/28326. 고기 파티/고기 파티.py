import sys
from bisect import bisect_right

input = sys.stdin.readline
mii = lambda : map(int, input().split())

N, M = mii()

arr = []
sidx = []
for _ in range(N):
    s, e, t = mii()
    arr.append((s, e, t))
    sidx.append(s)

arr.sort()
sidx.sort()

size = 1
while size <= N:
    size <<= 1
tree = [0] * (2 * size)
arr_idx = [0] * (2 * size)

def update(i):
    while i:
        ii = 2 * i + (1 if tree[2 * i] < tree[2 * i + 1] else 0)
        tree[i] = tree[ii]
        arr_idx[i] = arr_idx[ii]
        i //= 2 

for i in range(N):
    idx = i + size
    tree[idx] = arr[i][1]
    arr_idx[idx] = i
    update(idx // 2)

def query(x, y):
    ans = 0
    while True:
        idx = x + size
        ai = -1
        while idx:
            if idx & 1 == 0:
                if y <= tree[idx]:
                    ai = arr_idx[idx]
                    break
                idx -= 1
            idx //= 2
            
        if ai < 0:
            break

        ans += arr[ai][2]
        ai += size
        tree[ai] = -1
        update(ai // 2)
    return ans

for _ in range(M):
    x, y = mii()
    px = bisect_right(sidx, x) - 1
    py = bisect_right(sidx, y) - 1
    print(query(px, y + 1))
    query(px, x + 1)
    query(py, y + 1)