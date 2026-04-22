import sys
from itertools import combinations

n, l, r = map(int, sys.stdin.readline().split())
a = list(map(int, sys.stdin.readline().split()))

def gcd(x, y):#최대공약수
   while y:
       x, y = y, x % y
   return x

def lcm(x, y):#최소공배수
   return x * y // gcd(x,y)

sums = 0
for i in range(n):
    sums += r//a[i] - l//a[i] + (not l%a[i])

for i in range(2, n+1):# 벤다이어그램 생각하기
    comb = list(combinations(a, i))#i개 만큼 A로부터 뽑아서 최소공배수를 구하기
    temp = 0
    for c in comb:
        divider = lcm(c[0], c[1])#한 번에 여러개의 공배수를 못구하니까 일단 1, 2번 숫자로 만들고
        for j in range(i-2):
            divider = lcm(divider, c[j+2])# 그 이후에 하나씩 (공배수, A의 원소)의 공배수를 구하자
        temp += r//divider - l//divider#(1~r 까지 배수) - (1~l까지 배수)
        temp += (not l%divider)# 만약 l이 최소공배수의 배수라면 그것도 포함해야하므로 나머지가 1인 경우 더해주자.
    if i%2:#홀 수 번째 조합들의 경우(숫자를 홀수개 뽑아서 공배수를 계산한 경우)
        sums += temp#(전체 갯수에 더하기)
    else:
        sums -= temp#숫자를 짝수개 뽑은 경우 전체갯수에서 빼주자!
print(sums)