import sys
from bisect import bisect_left

input = sys.stdin.readline

# 입력
N = int(input())
s1 = list(map(int, input().split()))
s2 = list(map(int, input().split()))

# 전구 번호 -> 전구 위치
pos = [0] * (N + 1)
for i in range(N):
    pos[s2[i]] = i

# 각 스위치에 연결된 전구 위치 리스트
b = [pos[num] for num in s1]

tails = []       # 길이가 k+1인 증가 부분 수열의 최소 마지막 값
tails_idx = []   # tails[k]에 해당하는 원본 리스트(b)의 인덱스
parent = [-1] * N  # 역추적용 이전 인덱스 기록

for i in range(N):
    idx = bisect_left(tails, b[i])

    if idx == len(tails):
        tails.append(b[i])
        tails_idx.append(i)
    else:
        tails[idx] = b[i]
        tails_idx[idx] = i

    # 현재 원소(i) 바로 앞에 연결될 원소의 인덱스 기록
    if idx > 0:
        parent[i] = tails_idx[idx - 1]

# 역추적: 가장 긴 수열의 마지막 인덱스부터 거슬러 올라감
ans = []
curr = tails_idx[-1]
while curr != -1:
    ans.append(s1[curr])
    curr = parent[curr]

# 오름차순 정렬 후 출력
ans.sort()
print(len(ans))
print(*ans)