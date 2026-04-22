#25401 카드 바꾸기
n = int(input())
nums=list(map(int,input().split()))

answer = 1000000 
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if i==j:
            continue

        gap = (nums[j]-nums[i])/(j-i)
        #print('----', nums[i],nums[j],gap)
        if int(gap) != gap:
            continue

        count = 0
        for k in range(len(nums)):
            new = nums[i] + (k-i)*gap
            #print(new, gap, k, nums[k] )
            if  new != nums[k]:
                count += 1 

        answer = min(answer,count)

print(answer)