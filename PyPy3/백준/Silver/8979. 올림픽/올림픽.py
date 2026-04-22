N,K=map(int,input().split())
arr=[]
for _ in range(N):
    arr.append(list(map(int,input().split())))

arr.sort(key=lambda k:(-k[1],-k[2],-k[3]))
# print(*arr,sep='\n')
prev=[]
rank=0
for i in range(0,N):
    current = arr[i][1:]

    if prev!=current:
        rank=i+1
    
    if K==arr[i][0]: 
        print(rank)
        break 

    #print(rank,current)        
    prev=current