import sys

def solve():
    input = sys.stdin.readline
    n = int(input().strip())
    a = list(map(int, input().split()))  # a[0] = height 1의 정보

    line = []
    for h in range(n, 0, -1):            # 큰 키부터
        line.insert(a[h - 1], h)         # a[h-1] = h 앞에 있어야 하는 큰 사람 수
    print(*line)

if __name__ == "__main__":
    solve()
