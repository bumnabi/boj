M=int(input())
N=int(input())

jegob=[i*i for i in range(1,101)]
ans_sum=0
ans_min=10001
for i in range(min(M,N),max(M,N)+1):
    if i in jegob:
        ans_sum+=i 
        ans_min=min(ans_min,i)

if ans_sum==0:
    print(-1)
else:
    print(ans_sum)
    print(ans_min)