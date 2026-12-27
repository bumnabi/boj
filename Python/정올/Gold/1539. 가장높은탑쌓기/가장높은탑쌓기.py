import sys
input = sys.stdin.readline

N = int(input())
# [넓이, 높이, 무게, 원래 번호]
arr = [list(map(int, input().split())) + [i + 1] for i in range(N)]

# 넓이 기준 내림차순 정렬 (인덱스가 작을수록 아래쪽 벽돌)
arr.sort(reverse=True)

dp_h = [0] * N      # dp_h[i] : i번째 벽돌을 가장 위에 놓았을 때의 최대 높이
dp_cnt = [1] * N    # dp_cnt[i] : 그때 사용된 벽돌의 개수
prev = [-1] * N     # prev[i] : i번째 벽돌 바로 아래에 놓인 벽돌의 인덱스

for i in range(N):
    _, h1, w1, _ = arr[i]
    dp_h[i] = h1

    for j in range(i):
        _, _, w2, _ = arr[j]
        # 넓이는 이미 정렬로 보장되므로 무게(w2 > w1)와 최대 높이 갱신 여부만 확인
        if w2 > w1 and dp_h[j] + h1 > dp_h[i]:
            dp_h[i] = dp_h[j] + h1
            dp_cnt[i] = dp_cnt[j] + 1
            prev[i] = j

# 최대 높이를 만드는 가장 위쪽 벽돌의 인덱스 찾기
idx = dp_h.index(max(dp_h))
print(dp_cnt[idx])

# 가장 위 벽돌부터 가장 아래 벽돌까지 역추적 출력
while idx != -1:
    print(arr[idx][3])
    idx = prev[idx]