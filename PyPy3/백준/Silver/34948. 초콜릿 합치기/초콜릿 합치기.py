#높이가 같아야 하고, 긴 초코릿은 짧게 자를수 있다. 
#초콜릿을 길이순으로 정렬한다.
#짧은 초콜릿으로 길이를 통일했을 때 면적
#다음 초코릿으로 길이를 통일했을 때 면적
#와 같이 모든 길이로 초콜릿 길이를 통일 했을 때의 면적을 각각 모두 구하고 최대값을 취한다. 
#계산을 쉽게 하기 위해서 누적합을 미리 구해두고 각 초콜릿 높이일때 누적합을 곱하기만 하면 된다.
import sys
input=sys.stdin.readline

N=int(input())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
c=[(h,w) for h,w in zip(a,b)]
c.sort()

psum=[0]*N
psum[N-1]=c[N-1][1] # 높이가 가장 높은 초코릿부터 왼쪽으로 이동하며 누적합을 구한다.
for i in range(N-2,-1,-1):
    psum[i]=psum[i+1]+c[i][1] # i번째 초콜릿 높이 일때 남은 width의 합

ans=0
for i in range(N):
    ans=max(ans,psum[i]*c[i][0])

print(ans)