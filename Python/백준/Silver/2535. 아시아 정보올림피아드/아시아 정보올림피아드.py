N=int(input())
arr=[list(map(int,input().split())) for _ in range(N)]
arr.sort(key=lambda x:(-x[2],x[0],x[1]))

ans=[arr[0],arr[1]]
if arr[0][0]==arr[1][0]==arr[2][0]:
    i=3
    while arr[i][0]==arr[0][0]:
        i+=1
    ans.append(arr[i])
else:
    ans.append(arr[2])

for row in ans:
    print(*row[:-1])