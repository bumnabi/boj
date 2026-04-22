color={} # values 최대값 
nums={} #숫자별 갯수 
is_straight=True 
max_n=0
#입력 및 숫자별,색상별 갯수 카운트
for _ in range(5):
    a,b=input().split()
    b=int(b)

    if a in color:
        color[a]+=1 
    else:
        color[a]=1 

    if b in nums:
        nums[b]+=1 
    else:
        nums[b]=1
    
    if max_n<b:
        max_n=b 

#연속 숫자 여부 판별
if len(nums.keys())==5:
    prev=0
    for cur in sorted(nums.keys()):
        if prev!=0 and (prev+1)!=cur:
            is_straight=False
            break
        prev=cur
else:
    is_straight=False

# print(color,is_straight,max_n)
# 1. 5장이 모두 색이 같고 숫자 연속 = 가장 높은 숫자 + 900
answer=0
if len(color.values())==1 and is_straight:
    answer=max_n+900
# 2. 4장의 숫자가 같을 때 = 같은 숫자 + 800
elif max(nums.values())==4:
    for n in nums.keys():
        if nums[n]==4:
            answer=n+800 
# 3. 숫자 3장 + 숫자 2장 = 3장이 같은 숫자x10을 곱 + 2장이 같은 숫자 + 700 
elif max(nums.values())==3 and len(nums.values())==2: # 같은숫자 3,2
    for n in nums.keys():
        if nums[n]==3:
            answer+=(n*10)
        elif nums[n]==2:
            answer+=(n+700)
# 4. 5장의 카드 색깔이 모두 같을 때 = 가장 높은 숫자 + 600
elif len(color.values())==1:
    answer=max_n+600
# 5. 5장의 숫자가 연속적일 때 = 가장 높은 숫자 + 500
elif is_straight:
    answer=max_n+500
# 6. 5장 중 3장의 숫자가 같을 때 = 같은 숫자 + 400, 
elif max(nums.values())==3 and len(nums.values())==3: #같은숫자 3,1,1
    for n in nums.keys():
        if nums[n]==3:
            answer=n+400
# 7. 5장 중 2장의 숫자가 같고 또 다른 2장의 숫자가 같을 때=큰 숫자*10을 곱 + 작은 숫자+ 300 , 
elif max(nums.values())==2 and len(nums.values())==3: #같은숫자 2,2,1
    big,small=0,10
    for n in nums.keys():
        if nums[n]==2:
            big=max(big,n)
            small=min(small,n)
    answer=big*10+small+300

# 8. 5장 중 2장의 숫자가 같을 때 = 같은 숫자 + 200
elif max(nums.values())==2 and len(nums.values())==4: #같은숫자 2,1,1,1
    for n in nums.keys():
        if nums[n]==2:
            answer=n + 200
# 9. 가장 큰 숫자 + 100
else:
    answer=max(nums.keys())+100

print(answer)