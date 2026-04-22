n = int(input())
nums = list(map(int,input().split()))

# 첫번째 숫자가 홀,짝수인지 구분한다.
count = 1
last_even = True if nums[0] % 2 == 0 else False
# 두번째 숫자부터 끝까지 홀,짝,홀,짝 나오는 패턴의 갯수를 카운트 한다.
# 홀수면 다음짝수가 나오면 count+=1, 짝수면 다음 홀수가 나오면 count +=1
for i in nums[1:]:
    if last_even and i%2==1:
        count+=1 
        last_even = False 
    elif last_even == False and i%2==0:
        count+=1 
        last_even = True 

print(count)