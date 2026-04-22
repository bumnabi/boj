import sys
input = sys.stdin.readline
write = sys.stdout.write

MAX = 5000000

# 가장 작은 소인수를 저장할 리스트
spf = list(range(MAX + 1))  # spf[i] = i의 최소 소인수

# 에라토스테네스 체 기반으로 spf 채우기
for i in range(2, int(MAX ** 0.5) + 1):
    if spf[i] == i:  # i가 소수일 때만
        for j in range(i * i, MAX + 1, i):
            if spf[j] == j:
                spf[j] = i

def factorize(n):
    res = []
    while n > 1:
        res.append(str(spf[n]))
        n //= spf[n]
    return res

# 입력
N = int(input())
A = list(map(int, input().split()))

# 결과 출력
for num in A:
    write(' '.join(factorize(num)) + '\n')
