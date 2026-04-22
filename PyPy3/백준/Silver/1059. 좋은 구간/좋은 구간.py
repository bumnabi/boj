L=int(input())
arr=list(map(int,input().split()))
arr.sort()
n=int(input())

if arr[0] > n:
    arr.insert(0,0)

ans=0
for i in range(len(arr)-1):
    if arr[i]< n <arr[i+1]:
        #시작이 n보자 작은 값인 갯수
        ans+= (n-(arr[i]+1)) * (arr[i+1]-n)

        #시작이 n인 갯수
        ans+=arr[i+1]-n-1
        break
print(ans)