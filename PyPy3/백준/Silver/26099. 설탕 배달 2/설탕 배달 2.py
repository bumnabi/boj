N=int(input())

ans=0
while N>=0 and N%5 != 0:
    ans+=1
    N-=3
ans+=N//5
print(ans if ans and N>=0 else -1)