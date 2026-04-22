#입력 및 초기화 
N=int(input())
nums=list(map(int,input().split()))

#모든 숫자에 대해서 검사를 수행하고, 최소 값이 answer
min_sum=10**10
answer=-1
for n in range(0,max(nums)+1):
    temp=0
    for num in nums:
        temp += abs(num-n)
    
    if min_sum > temp:
        min_sum=temp 
        answer=n 
print(answer)