#빵
n = int(input())

# A : 빵집까지 걸리는 시간 
# B : 빵이 들어오는데 걸리는 시간 
answer = 1001
for i in range(n):
    A,B = map(int, input().split())

    # 빵이 들어오는시간보다 빵집에 가는 시간이 짧으면 (=빵을 살수 있는 경우이면)
    if A <= B :
        # 빵이 들어오는 최소시간을 구한기 위한 코드 
        # ( 최소값 찾는 알고리즘, 점점 작은걸 찾는다! )
        if B  < answer:
            answer = B 

# answer가 1001이라면, 빵을 사지 못한경우이기 때문에 -1 
if answer == 1001:
    answer = -1

# 결과 출력
print(answer)
