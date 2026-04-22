n,m = map(int,input().split())
a = list(map(int, input().split()))

left=right=ans=0
sum=a[0]
while True:
    if m <= sum:
        if m==sum: ans+=1
        sum -= a[left]
        left+=1
    else:
        right += 1 
        if right==n: break
        sum += a[right]        

print(ans)