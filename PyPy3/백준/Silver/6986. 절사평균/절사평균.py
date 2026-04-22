N,K=map(int,input().split())
nums=[]
for _ in range(N):
    nums.append(float(input()))

nums.sort()

if K!=0:
    #절사평균 
    avg=sum(nums[K:-K])/(N-(2*K))+0.00000001
    print (f'{avg:.02f}'  ) 

    #보정평균 
    avg=(K*nums[K] + sum(nums[K:-K]) + nums[-K-1]*K)/N+0.00000001
    print ( f'{avg:.02f}' ) 
else:
    avg=round(sum(nums)/N,2)
    print ( f'{avg:.02f}' )
    print ( f'{avg:.02f}' )