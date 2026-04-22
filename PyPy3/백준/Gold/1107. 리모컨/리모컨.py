def num_search(next_num,gap):
    while True:
        isvalid=True  
        for i in str(next_num):
            if int(i) not in nums:
                isvalid=False 
                break 
        if isvalid:
            ret=len(str(next_num))+abs(next_num-target)
            break 
        next_num=next_num+gap 
        if next_num > 1000000 or next_num < 0: 
            return 1000000 
    return ret 

nums=set(list(range(10)))
target=int(input())
n=int(input())
if n!=0:
    gojang=set(list(map(int,input().split())))
    nums=nums-gojang

ans1=num_search(target, 1)
ans2=num_search(target,-1)
ans3=abs(target-100)
print(min(ans1,ans2,ans3))