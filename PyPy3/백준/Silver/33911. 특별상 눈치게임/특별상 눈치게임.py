import sys
import math
input = sys.stdin.readline

def nCk(n, k):
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)

N = int(input())
cnt = [0] * 101  # 1..100

for _ in range(N):
    a, b, c = map(int, input().split())
    cnt[a] += 1
    cnt[b] += 1
    cnt[c] += 1

ans = 0
must = 0     # (X보다 큰) cnt==1 의 개수: 반드시 골라야 하는 수
cannot = 0   # (X보다 큰) cnt==0 의 개수: 절대로 고르면 안 되는 수

for x in range(100, 0, -1):
    if cnt[x] == 0:
        # X를 점수로 삼는 경우 (우리는 X를 반드시 선택)
        free_pool = 99 - cannot - must
        need = 2 - must          # 남은 자리 수
        ans += nCk(free_pool, need)

        # 다음 X(<x)로 내려갈 때, 현재 x는 "X보다 큰 cnt==0" 항목이 됨
        cannot += 1

    elif cnt[x] == 1:
        # 다음 X에 대해 이 수를 반드시 골라야 함
        must += 1
        if must >= 3:
            break  # 더 내려가도 X를 포함해 3개를 채울 수 없음

    # cnt[x] >= 2 : 제약에 영향 없음

print(ans)
