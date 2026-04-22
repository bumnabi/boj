import sys
input=sys.stdin.readline

#각 자리별로 리스트에 저장
N=int(input())
arr=[[],[],[],[]]
for i in range(N):
    l=list(map(int,input().split()))
    for i,v in enumerate(l):
        arr[i].append(v)

#0,1번째 수의 합을 dictionary에 저장하고 갯수 카운트
dic_01={}
for i in range(N):
    for j in range(N):
        v=arr[0][i]+arr[1][j]
        if v not in dic_01: 
            dic_01[v]=1
        else:
            dic_01[v]+=1

#2,3번째 수의 합의 - 가 dic_01에 있으면 갯수를 누적
ans=0
for i in range(N):
    for j in range(N):
        v=arr[2][i]+arr[3][j]
        if -v in dic_01: 
            ans += dic_01[-v]

print(ans)