import sys
input = sys.stdin.readline

N = int(input())
points = [list(map(int, input().split())) for _ in range(N)]
cnt = 0
for i in range(N-2):
    for j in range(i+1, N-1):
        for k in range(j+1, N):
            # 인덱스에 해당하는 좌표값을 먼저 변수에 넣어준다.
            A, B, C = points[i], points[j], points[k]
            # 각 변의 길이
            d1 = (A[0]-B[0])**2 + (A[1]-B[1])**2
            d2 = (B[0]-C[0])**2 + (B[1]-C[1])**2
            d3 = (C[0]-A[0])**2 + (C[1]-A[1])**2
            # 피타고라스 정리
            m=max(d1,d2,d3)
            if m == d1+d2+d3-m:
                cnt += 1
print(cnt)