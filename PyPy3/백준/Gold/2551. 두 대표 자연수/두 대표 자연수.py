# N=int(input())
# l=list(map(int,input().split()))
# l.sort()
# if N%2==1:
#     median = [l[N//2]]
# else:
#     median=[l[N//2-1],l[N//2]]
# avg = int(f'{sum(l)/N:0.0f}')

# ans1,ans2=0,0

# temp1=0
# temp2=0
# for i in l:
#     temp1+=abs(i-median[0])
#     if len(median)==2:
#         temp2+=abs(i-median[1])
#     ans2+=(i-avg)**2

#     # print(i,temp1,temp2,ans2,median)

# if len(median)==1:
#     ans1=median
# else:
#     if temp1<=temp2:
#         ans1=median[0]
#     else:
#         ans1=median[1]

# print(ans1,avg)

from collections import Counter

def solve_boj_2551():
    import sys
    input = sys.stdin.readline

    N = int(input())
    arr = list(map(int, input().split()))
    count = Counter(arr)

    # 누적합용 배열
    prefix_count = [0] * 10001
    prefix_sum = [0] * 10001
    prefix_sqsum = [0] * 10001

    for i in range(1, 10001):
        cnt = count[i]
        prefix_count[i] = prefix_count[i-1] + cnt
        prefix_sum[i] = prefix_sum[i-1] + cnt * i
        prefix_sqsum[i] = prefix_sqsum[i-1] + cnt * i * i

    total_count = prefix_count[10000]
    total_sum = prefix_sum[10000]
    total_sqsum = prefix_sqsum[10000]

    # 1. 절댓값 차이 최소 → 중앙값
    median_target = (total_count + 1) // 2
    a = next(i for i in range(1, 10001) if prefix_count[i] >= median_target)

    # 2. 제곱차이 최소 → 평균에 가까운 수
    min_sq = float('inf')
    b = -1
    for i in range(1, 10001):
        x = i
        sq_sum = total_sqsum - 2 * x * total_sum + x * x * total_count
        if sq_sum < min_sq:
            min_sq = sq_sum
            b = x

    print(a, b)

solve_boj_2551()