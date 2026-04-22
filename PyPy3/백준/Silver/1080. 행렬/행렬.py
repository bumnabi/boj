N,M=map(int,input().split())
A=[list(map(int,list(input()))) for _ in range(N)]
B=[list(map(int,list(input()))) for _ in range(N)]

def flip(y,x,arr):
    for y1 in range(3):
        for x1 in range(3):
            arr[y+y1][x+x1]=1-arr[y+y1][x+x1]

ans=0
for y in range(N-2):
    for x in range(M-2):
        if A[y][x]!=B[y][x]:
            flip(y,x,A)
            ans+=1

print(ans if A==B else -1)