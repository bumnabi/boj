n=int(input())
arr=list(map(int,input().split()))
#후보 숫자들을 저장할 리스트 
can=[]
#끝에서부터 탐색해온다. 
for i in range(len(arr)-1,-1,-1):
    #후보중에 현재 값보다 작은 값이 있으면
    if can and min(can) < arr[i]:
        #정렬된 후보에서 현재값 보다 작은 값 중 가장 큰 값을 찾는다.
        for j in sorted(can,reverse=True):
            if j < arr[i]:
                #현재 값을 후보에 추가하고,찾은 값 j는 후보에서 제외한다.
                can.append(arr[i])
                can.remove(j)
                break 
        #현재값을 j로 정하고 
        arr[i]=j
        #그 이후 값들은 역순 정렬하여 i이후에 붙인다.
        arr=arr[:i+1]+sorted(can,reverse=True)
        break 
    else: #그렇지 않으면 현재 값을 후보값에 추가한다
        can.append(arr[i])
        arr[i]=0

#후보 길이가 n이면 정렬할 필요가 없는 상태
if len(can)==n:
    print(-1)
else:
    print(*arr)