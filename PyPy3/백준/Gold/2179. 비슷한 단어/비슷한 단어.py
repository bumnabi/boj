def compare(a,b):
    global max_i
    i=0
    min_len=min(len(arr[a][0]),len(arr[b][0]))
    while i<min_len and arr[a][0][i]==arr[b][0][i]:
        i+=1

    arr[a][2]=max(i,arr[a][2])
    arr[b][2]=max(i,arr[b][2])

    max_i=max(i,max_i)

    if arr[a][0]==arr[b][0]:
        arr[b][2]=0

N=int(input())
arr=[ [input(),i,0] for i in range(N)]

arr.sort()
max_i=0

for j in range(1,N):
    compare(j-1,j)

# print(*arr)
arr.sort(key=lambda x:x[1])

cnt=0
for data in arr:
    if data[2]==max_i:
        if cnt==0:
            print(data[0])
            cnt+=1
            data_1st=data[0]
        elif data_1st[:max_i]==data[0][:max_i]:
            print(data[0])
            cnt+=1
    
    if cnt==2: break