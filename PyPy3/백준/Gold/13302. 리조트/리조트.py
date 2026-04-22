import sys
from functools import lru_cache

input = sys.stdin.readline

N, M = map(int, input().split())
closed = set()
if M > 0:
    closed = set(map(int, input().split()))

@lru_cache(maxsize=None)
def solve(day: int, coup: int) -> int:
    # day: 1..N+?, coup: 보유 쿠폰 수
    if day > N:
        return 0

    # 리조트에 못 가는 날은 비용 없이 다음 날로
    if day in closed:
        return solve(day + 1, coup)

    # 가는 날: 네 가지 선택 중 최소
    best = 10_000 + solve(day + 1, coup)            # 1일권
    best = min(best, 25_000 + solve(day + 3, coup + 1))  # 3일권(+쿠폰1)
    best = min(best, 37_000 + solve(day + 5, coup + 2))  # 5일권(+쿠폰2)
    if coup >= 3:                                    # 쿠폰 3장으로 1일 무료
        best = min(best, solve(day + 1, coup - 3))
    return best

print(solve(1, 0))
