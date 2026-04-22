from collections import deque

def solve(N, A, B, p1, p3, p5, ppair):
    INF = float('inf')

    # dp[day][남은 티켓일수(한국이)][남은 티켓일수(정올이)]
    dp = [[[INF]*6 for _ in range(6)] for _ in range(N+2)]
    dp[0][0][0] = 0
    queue = deque()
    queue.append((0, 0, 0))

    while queue:
        day, t1, t2 = queue.popleft()
        cost = dp[day][t1][t2]

        if day == N: continue

        nt1 = max(t1 - 1, 0)
        nt2 = max(t2 - 1, 0)
        # 티켓을 사지 않고 다음달 이동을 하는게  가장 비용을 줄이는 방법이므로 
        # 두명다 티켓을 사지 않아도 되는지, 
        # 두명중 한명이라도 티켓을 사지 않아도 되는지 우선적으로 검토
        # 그 이후에 티켓을 구매할 수 있는 모든 방법으로 티켓을 구해한다. 

        # 1. 2명 모두 티켓 구입없이 기존 티켓으로 다음달 이동
        if (A[day] == 0 or t1 > 0) and (B[day] == 0 or t2 > 0):
            if dp[day+1][nt1][nt2] > cost:
                dp[day+1][nt1][nt2] = cost
                queue.append((day+1, nt1, nt2))

        # 2. 한국이만 티켓 구매
        if A[day] == 1 and (B[day] == 0 or t2 > 0):
            for d, p in [(1, p1), (3, p3), (5, p5)]:
                if dp[day+1][d-1][nt2] > cost + p:
                    dp[day+1][d-1][nt2] = cost + p
                    queue.append((day+1, d-1, nt2))

        # 3. 정올이만 티켓 구매
        if B[day] == 1 and (A[day] == 0 or t1 > 0):
            for d, p in [(1, p1), (3, p3), (5, p5)]:
                if dp[day+1][nt1][d-1] > cost + p:
                    dp[day+1][nt1][d-1] = cost + p
                    queue.append((day+1, nt1, d-1))

        # 4. 두명 모두 티켓구입
        # 묶음권
        if dp[day+1][3][3] > cost + ppair:
            dp[day+1][3][3] = cost + ppair
            queue.append((day+1, 3, 3))

        # 9가지 방법으로 모두구입
        for d1, p_k in [(1, p1), (3, p3), (5, p5)]:
            for d2, p_j in [(1, p1), (3, p3), (5, p5)]:
                if dp[day+1][d1-1][d2-1] > cost + p_k + p_j:
                    dp[day+1][d1-1][d2-1] = cost + p_k + p_j
                    queue.append((day+1, d1-1, d2-1))

    return min(min(dp[N][j]) for j in range(6))

# 입력 처리
if __name__ == "__main__":
    N = int(input())
    A = list(map(int, input().strip()))
    B = list(map(int, input().strip()))
    p1, p3, p5, ppair = map(int, input().split())

    result = solve(N, A, B, p1, p3, p5, ppair)
    print(result)