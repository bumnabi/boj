N,K=map(int,input().split())
arr=list(map(int,input().split()))
arr2=[]
for i,v in enumerate(arr):
    arr2.append((i,v))
arr.clear()

arr2.sort(key=lambda key:-key[1])
arr2=arr2[:K]
arr2.sort()
# print(*arr2,sep='\n')
answer=0
for i in range(len(arr2)):
    answer+=( arr2[i][1] - i )

print(answer)