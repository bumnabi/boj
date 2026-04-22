import sys
sys.setrecursionlimit(10**7)
input = sys.stdin.readline

N, Q = map(int, input().split())

# 1. S_N 길이 메모이제이션
len_cache = {}

def get_len(n: int) -> int:
    if n in len_cache:
        return len_cache[n]
    if n == 1:
        len_cache[n] = 1
    else:
        m = n // 2
        len_cache[n] = 2 * get_len(m) + 1
    return len_cache[n]

get_len(N)  # 미리 한번 계산해서 캐시 채워두기

# 2. S_N[x] (1-indexed) 구하는 함수
def get_char(n: int, x: int) -> str:
    if n == 1:
        return '1'
    m = n // 2
    L = get_len(m)
    if x == L + 1:
        return '1' if (n % 2 == 1) else '0'
    elif x <= L:
        return get_char(m, x)
    else:
        return get_char(m, x - L - 1)

# 3. 각 질의 처리
for _ in range(Q):
    i, j, k = map(int, input().split())
    # 투 포인터 (슬라이딩 윈도우)
    l = i
    zero_cnt = 0
    best = 0
    for r in range(i, j + 1):
        if get_char(N, r) == '0':
            zero_cnt += 1
        while zero_cnt > k:
            if get_char(N, l) == '0':
                zero_cnt -= 1
            l += 1
        if r - l + 1 > best:
            best = r - l + 1
    print(best)
