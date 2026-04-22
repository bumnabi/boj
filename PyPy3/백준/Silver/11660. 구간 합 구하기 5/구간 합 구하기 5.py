#11660 구간 합 구하기 5

import sys
nums = []
sums = [[]] # index를 1부터 시작하기 이해 dummy 추가

# 값 입력
n,m = map(int,sys.stdin.readline().strip().split())
for i in range(n):
    nums.append( list(map(int, input().split())))

# 각 숫자의 누적 합 구하기
for i in range(n):
    t = [0] # index를 1부터 시작하기 이해 dummy 0추가
    a = 0
    for j in range(n):
        a+=nums[i][j]
        t.append(a)
    sums.append(t)

# 입력값에 따라 구간 합 구하기
for i in range(m):
    x1,y1,x2,y2 = map(int, sys.stdin.readline().strip().split())
    
    a = 0
    # x는 행
    for i in range(x1,x2+1):
        #print(i,x2,x1,sums[i][x2],sums[i][x1-1])
        # y 열
        a += (sums[i][y2] - sums[i][y1-1])
    print(a)