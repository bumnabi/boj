import sys
input=sys.stdin.readline

for _ in range(int(input())):
    N=int(input())
    l=list(map(int,input().split()))
    l.sort()

    left=[]
    right=[]
    for i in range(1,N):
        if i%2==1:
          left.append(l[i])
        else:
          right.append(l[i])
    left.reverse()
    new_l=left + [l[0]] + right
    ans=0
    for i in range(1,N):
      v=abs(new_l[i-1]-new_l[i])
      ans=max(ans,v)
    ans=max(ans,abs(new_l[0]-new_l[-1]))
    print(ans)