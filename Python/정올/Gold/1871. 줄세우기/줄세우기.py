import sys
from bisect import bisect_left

input = sys.stdin.readline

n = int(input())
arr = [int(input()) for _ in range(n)]

# tails[i]: 길이가 (i + 1)인 증가 부분 수열의 마지막 원소 중 최솟값
tails = []

for x in arr:
    # 현재 값 x가 들어갈 위치를 이분 탐색으로 탐색
    idx = bisect_left(tails, x)
    
    if idx == len(tails):
        tails.append(x)  # 가장 큰 값이면 뒤에 추가 (LIS 길이 증가)
    else:
        tails[idx] = x   # 기존 위치의 값을 더 작은 값으로 갱신

print(n-len(tails))