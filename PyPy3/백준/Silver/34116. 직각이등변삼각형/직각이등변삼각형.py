import sys
input=sys.stdin.readline
N=int(input())
l=[]
min_y,max_y=10**10,-10**10
for _ in range(N):
    x,y=map(int,input().split())
    l.append((x,y))
    min_y=min(min_y,y)
    max_y=max(max_y,y)

#case1 : min_y를 지나는 이등변 삼각형
l_x=10**10
r_x=-10**10
for x,y in l:
    gap=y-min_y
    l_x=min(l_x,x-gap)
    r_x=max(r_x,x+gap)
ans=r_x-l_x

#case2 : max_y를 지나는 이등변 삼각형
l_x=10**10
r_x=-10**10
for x,y in l:
    gap=max_y-y
    l_x=min(l_x,x-gap)
    r_x=max(r_x,x+gap)
ans=min(ans,r_x-l_x)

print(ans)