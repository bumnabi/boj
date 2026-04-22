n=int(input())
l=list(map(int,input().split()))

ps=[0]*n
for i in range(len(l)):
  ps[i]=ps[i-1]+l[i]

ans=0
for i in range(1,n):
  ans=(ans+ps[i-1]*l[i])%1000000007
print(ans%1000000007)