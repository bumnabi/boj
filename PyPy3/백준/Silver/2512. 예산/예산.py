def sol(b,M):
    b.sort()
    accum_sum=[0]*N

    accum_sum[0]=b[0]
    for i in range(1,N):
        accum_sum[i]=accum_sum[i-1]+b[i]

    for i in range(N-2,-1,-1):
        if accum_sum[i]+b[i]*(N-1-i) <= M:
            left,right=b[i],b[i+1]
            remain_sum=M-accum_sum[i]
            remain_cnt=N-1-i
            break
    else:
        left,right=0,b[0]
        remain_sum=M
        remain_cnt=N
    
    #print(left,right,accum_sum[i])
    answer=0
    while left <= right:
        mid=(left+right)//2 

        if mid*remain_cnt == remain_sum:
            answer=mid
            break
        elif mid*remain_cnt < remain_sum:
            answer=mid
            left=mid+1
        else:
            right=mid-1

    return answer

N=int(input())
budget=list(map(int,input().split()))
MAX=int(input())

if sum(budget) <= MAX:
    print(max(budget))
else:
    print(sol(budget,MAX))