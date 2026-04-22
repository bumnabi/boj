n=int(input())
arr=[]

for i in range(n):
    arr.append(list(map(int,input().split())))

answer=0
def getmax_profit(idx,profit):
    global answer
    
    if idx>n:
        return 
    else:
        answer=max(answer,profit)

    for i in range(idx,n):
        getmax_profit(i+arr[i][0],profit+arr[i][1])

getmax_profit(0,0)
print(answer)