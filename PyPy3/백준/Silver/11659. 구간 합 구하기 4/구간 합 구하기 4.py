#11659 구간 합 구하기 4
n,m = map(int,input().split())
nums = list(map(int, input().split()))

#print(nums)
sums = [0]*(len(nums)+1)
#누적 합 계산
for i,v in enumerate(nums):
    sums[i+1] = sums[i]+v

#print(sums)
#입력값에 따른 값 출력
for i in range(m):
    s,e = map(int,input().split())
    print(sums[e]-sums[s-1])