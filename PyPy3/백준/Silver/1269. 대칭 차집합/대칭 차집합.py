input()
a=set(map(int,input().split()))
b=set(map(int,input().split()))

ans=len(a-b)+len(b-a)
print(ans)