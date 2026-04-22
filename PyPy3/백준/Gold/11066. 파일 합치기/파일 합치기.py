import sys
input = sys.stdin.readline

INF = 10**18
for _ in range(int(input())):
    K = int(input())
    L = list(map(int, input().split()))

    # 1-indexed
    ps = [0] * (K + 1)  # prefix sum
    for i in range(1, K + 1):
        ps[i] = ps[i - 1] + L[i - 1]

    # dp[i][j]: i..j 구간 합치는 최소 비용
    # opt[i][j]: 위 dp의 최적 분할점 (Knuth)
    dp  = [[0] * (K + 2) for _ in range(K + 2)]
    opt = [[0] * (K + 2) for _ in range(K + 2)]
    for i in range(1, K + 1):
        dp[i][i] = 0
        opt[i][i] = i

    # 길이 2..K
    for length in range(2, K + 1):
        for i in range(1, K - length + 2):
            j = i + length - 1

            # Knuth: 탐색 범위 축소
            left  = opt[i][j - 1]
            right = opt[i + 1][j]

            best = INF
            bestk = left
            total = ps[j] - ps[i - 1]  # W(i,j): 구간합

            # k를 [left, right]로만 탐색
            for k in range(left, right + 1):
                cost = dp[i][k] + dp[k + 1][j] + total
                if best > cost:
                    best = cost
                    bestk = k

            dp[i][j] = best
            opt[i][j] = bestk
    #answer
    print(dp[1][K])