import sys
input = sys.stdin.readline

M = int(input())

# 특별 케이스: M = 1
if M == 1:
    # 문제 A, B 둘 다 길이가 1
    print(1, 1)
    sys.exit(0)

# 1) 문제 A: 길이가 최대인 수열의 길이 n
# 3으로 최대한 쪼갰을 때의 개수 = ceil(M/3)
n = (M + 2) // 3

# 2) 문제 B: 길이가 최소인 수열의 길이 m
m_val = M
m_len = 0

# (1) 먼저 4로 나누어 떨어지는 만큼 4로 나눔
while m_val % 4 == 0:
    m_val //= 4
    m_len += 1

# (2) 남은 수를 소인수분해 (2부터 sqrt(m_val)까지)
factor = 2
while factor * factor <= m_val:
    while m_val % factor == 0:
        m_val //= factor
        m_len += 1
    factor += 1

# (3) 마지막에 1보다 큰 소수가 남아 있으면 그것도 한 번 카운트
if m_val > 1:
    m_len += 1

print(n, m_len)
