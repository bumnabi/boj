#길이로 정렬하고, 2중 for문으로 접두어가 없는 단어의 개수를 카운트 한다
N=int(input())
arr=[input() for _ in range(N)]
arr.sort(key=len)

answer=0
for i in range(N):
    for j in range(i+1,N):
        if arr[j].startswith(arr[i]):
            break 
    else:
        answer+=1

print(answer)