# 입력 
n = int(input())
nums = list(map(int,input().split()))


# 끝에서 부터 거꾸로 계산하여야 한다. 
# 왜냐하면 1식 속도를 줄여야 하기 때문이다. 

# 도착점에서 0이 되어야 하기 때문에 마지막은 항상 1이여야 한다.
#values = [1]
result = 1
last = 1 # 마지막 값을 기억

# -2 부터 0 까지 거꾸로 인덱스를 만든다. 
for i in range(n-2,-1,-1):
    
    # 마지막보다 제한 속도가 크면 +1 
    if nums[i] > last:
        last += 1 
    # 마지막보다 제한 속도가 낮으면 num[i] 으로 속도 변경 
    elif nums[i] < last:
        last = nums[i]

    # 생략되었으나 nums[i] == last 인 경우 last는 그냥 유지한다. 

    result += last 
    
    # 실제 속도 값을 출력하고 싶다면, 주석해제 
    #values.append(result)

print(result)
# 실제 속도 값을 출력하고 싶다면, 주석해제 
#print(*values[::-1])
