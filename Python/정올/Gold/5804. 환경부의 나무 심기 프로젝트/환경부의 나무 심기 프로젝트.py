import sys
from bisect import bisect_left as bl

# 이진 탐색을 활용한 그룹 분리

# 거리 dist 간격으로 나무를 심었을 때 몇 그루 심는지 카운트
def check(dist):
    ret=0
    prev_tree=0
    for i in range(1,N):
        if l[i] - l[prev_tree] >= dist:
            prev_tree=i
            ret+=1

    return ret+1

# 입력
input=sys.stdin.readline
N,M=map(int,input().split())
l=[int(input()) for _ in range(N)]
l.sort()

#binary search
ans=0
left,right=1,max(l)
while left<=right:
    mid=(left+right)//2
    # M그루와 같거나 많이 심을 수 있다면, 거리를 더 늘리기 위해서 left를 키운다.
    if check(mid)>=M:
        ans=max(ans,mid)
        left=mid+1
    else:
        right=mid-1

#정답 출력
print(ans)