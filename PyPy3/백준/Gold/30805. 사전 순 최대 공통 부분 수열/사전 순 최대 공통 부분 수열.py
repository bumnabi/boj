import sys
input = sys.stdin.readline

N = int(input().strip())
A = list(map(int, input().split()))
M = int(input().strip())
B = list(map(int, input().split()))

# (값, 인덱스)를 값 내림차순, 인덱스 오름차순으로 정렬
pa = sorted(((A[i], i) for i in range(N)), key=lambda x: (-x[0], x[1]))
pb = sorted(((B[j], j) for j in range(M)), key=lambda x: (-x[0], x[1]))

i = j = 0
last_i = last_j = -1
ans = []

while i < N and j < M:
    va, ia = pa[i]
    vb, jb = pb[j]
    if va == vb:
        # 양쪽에서 모두 직전에 뽑은 위치 뒤에서 등장해야 subsequence 성립
        if ia > last_i and jb > last_j:
            ans.append(va)
            last_i, last_j = ia, jb
            i += 1; j += 1
        else:
            # 같은 값이지만 인덱스가 너무 이른 쪽을 전진
            if ia <= last_i: i += 1
            if jb <= last_j: j += 1
    else:
        # 더 큰 값을 가진 쪽을 전진 (사전순 최대를 우선 탐색)
        if va > vb:
            i += 1
        else:
            j += 1

print(len(ans))
print(*ans)
