N=int(input())
arr=[input() for _ in range(N)]

ans=''
for x in range(len(arr[0])):
    ch=arr[0][x]
    for y in range(N):
        if arr[0][x]!=arr[y][x]:
            ch='?'
            break
    ans+=ch
print(ans)