n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))

arr.sort()
ans=0
for i in range(1,n-1):
    case1 = arr[0] + arr[i] + arr[i+1]
    case2 = arr[i-1] + arr[i] + arr[-1]
    ans = max( abs(case1 - arr[i]*3), abs(case2 - arr[i]*3),ans)

print( ans)