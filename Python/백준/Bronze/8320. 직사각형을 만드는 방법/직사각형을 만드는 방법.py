N,ans=int(input()),0
for i in range(1,int(N**0.5)+1):ans+=(N//i+1-i)
print(ans)