import sys
import itertools

MAX = 1000000

# 소수를 구하는 함수 (에라토스테네스의 체)
def sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
    return [i for i in range(2, n + 1) if is_prime[i]], is_prime

# 메인 함수
def find_four_primes(N):
    if N < 8:  # 네 개의 소수의 합으로 표현할 수 없는 경우
        return -1

    # 소수 리스트와 소수 판별 리스트 생성
    primes, is_prime = sieve(N)

    # 홀수일 때와 짝수일 때의 케이스 구분
    if N % 2 == 0:
        # 짝수인 경우, 4로 나누는 조건에서 2를 포함할 수 있음
        first_two_primes = [2, 2]
    else:
        # 홀수인 경우, [2, 3]을 포함
        first_two_primes = [2, 3]

    # 나머지 합에서 두 소수를 찾는 부분
    target = N - sum(first_two_primes)
    for p in primes:
        if is_prime[target - p]:
            temp=first_two_primes + [p, target - p]
            temp.sort()
            return temp
    return -1

# 입력
N = int(input().strip())

# 결과 출력
result = find_four_primes(N)
if result == -1:
    print(result)
else:
    print(*result)