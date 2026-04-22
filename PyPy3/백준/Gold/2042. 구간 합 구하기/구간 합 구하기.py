#2024
# N : leaf node 수 
# M : 데이타 변경 횟수 
# K : 구간합 구하는 횟수
N,M,K=map(int,input().split())

arr=[]
for _ in range(N):
    arr.append(int(input()))

# treesize 계산
n=2
for i in range(1,N):
    n=2**i
    if N<n:
        break 
tree = [0]*(n*2)

#tree init 
def init(node, start, end):
    if start == end:
        tree[node] = arr[start]
        return

    mid = (start + end) // 2
    init(2 * node, start, mid)
    init(2 * node + 1, mid + 1, end)
    tree[node] = tree[2 * node] + tree[2 * node + 1]

init(1,0,N-1)

#query 
# node 현재 노드 
# start, end : 현재 노드의 범위 
# left, right : 구하고자 하는 범위
def query(node, start, end, left, right):
    if right < start or end < left:
        return 0

    if left <= start and end <= right:
        return tree[node]

    mid = (start + end) // 2
    q1 = query(2 * node, start, mid, left, right)
    q2 = query(2 * node + 1, mid + 1, end, left, right)
    return q1 + q2 

# node : 현재 node 번호 
# node의 시작 ~ 끝 범위
# idx : 변경되는 항목(입력으로 변경이 명시된 항목)의 idx
# diff : 변경치 
def update(node, start, end, idx, diff):
    if idx < start or end < idx:
        return

    tree[node] += diff

    if start != end:
        mid = (start + end) // 2
        update(2 * node, start, mid, idx, diff)
        update(2 * node + 1, mid + 1, end, idx, diff)
        
for _ in range(M+K):
    a, b, c = map(int, input().split())
    b -= 1
    if a == 1:
        diff = c - arr[b]
        arr[b] = c
        update(1, 0, N-1, b, diff)
    elif a == 2:
        c -= 1
        print(query(1, 0, N-1, b, c))