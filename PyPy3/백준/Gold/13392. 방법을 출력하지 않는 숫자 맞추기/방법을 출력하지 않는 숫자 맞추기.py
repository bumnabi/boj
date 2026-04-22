import sys
input = sys.stdin.readline
INF = 10**10

def solve():
    n = int(input())
    start = list(map(int, list(input().strip())))
    target = list(map(int, list(input().strip())))

    dp = [[INF]*10 for _ in range(n+1)]
    dp[0][0] = 0

    for i in range(n):
        for left_sum in range(10):
            if dp[i][left_sum] == INF:
                continue
            current = (start[i] + left_sum) % 10
            left_cnt = (target[i] - current + 10) % 10
            right_cnt = (10 - left_cnt) % 10

            nl = (left_sum + left_cnt) % 10
            dp[i+1][nl] = min(dp[i+1][nl], dp[i][left_sum] + left_cnt)
            dp[i+1][left_sum] = min(dp[i+1][left_sum], dp[i][left_sum] + right_cnt)
            # print(i,nl,left_sum)
    print(min(dp[n]))
    # print(*dp,sep='\n')
if __name__ == "__main__":
    solve()
