#2563 색종이, 실버5
arr=[[0]*101 for _ in range(101)]

#입력 및 좌표를 기준을 10,10 만큼씩 Marking
n=int(input())
for i in range(n):
    bx,by=map(int,input().split())
    for x in range(bx,bx+10):
        for y in range(by,by+10):
            arr[y][x]=1
#합 구하고 출력
ans=0
for i in arr:
    ans+=sum(i)
print(ans)