#알고리즘 설명(나무위키) 참고 : NlogN 시간복잡도를 가지는 두번째 알고리즘 사용
# https://url.kr/ccr2ti

import bisect

N=int(input())
A=list(map(int,input().split()))

dp=[0]*(N+1)
x=[0] # 현재 i까지 인덱스 범위에서 최장 문자열을 이루는 가장 작은 값을 저장
#전체 A에 대해서 
for i,a in enumerate(A):
    j=bisect.bisect_left(x,a) # 결과값 위치 j는 dp값 
    dp[i+1]=j # dp[0]은 비워두기 때문에 +1, +1 하지 않아도 결과는 똑같이 얻을 수 있다. 나무위키랑 맞추느라 +1
    if len(x)==j: # 마지막 항목으로 추가되어야 하는 경우
        x.append(a)
    elif x[j]>a:  #j 인덱스 값이 a보다 큰 경우 더 작은 a로 대체한다.
        x[j]=a

print(max(dp))