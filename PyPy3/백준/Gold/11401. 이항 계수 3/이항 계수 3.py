MOD = 1_000_000_007

# 빠른 거듭제곱을 이용한 모듈러 역수 계산
def mod_inv(x, mod):
    return pow(x, mod - 2, mod)

# 이항계수 계산 함수
def binomial_coefficient(n, r, mod=MOD):
    if r > n or r < 0:
        return 0
    
    # 팩토리얼 및 역원 배열을 미리 계산하여 저장
    factorial = [1] * (n + 1)
    for i in range(2, n + 1):
        factorial[i] = factorial[i - 1] * i % mod
    
    # nCr 계산
    return (factorial[n] * mod_inv(factorial[r], mod) % mod) * mod_inv(factorial[n - r], mod) % mod

# 사용 예시
# n, r = 4_000_000, 2_000_000
n,r=map(int,input().split())
result = binomial_coefficient(n, r)
print(result)
