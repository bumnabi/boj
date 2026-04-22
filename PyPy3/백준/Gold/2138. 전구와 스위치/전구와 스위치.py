def switch(arr,cnt):
    for i in range(1,N-1):
        if arr[i-1]!=target[i-1]:
            cnt+=1
            for j in range(i-1,i+2):
                arr[j] = not arr[j]
    if arr[-1]!=target[-1]:
        cnt+=1
        arr[-2]=not arr[-2]
        arr[-1]=not arr[-1]
    
    if arr==target:
        return cnt 
    return -1
    
N=int(input())
# not을 이용해 간편하게 처리하고 싶어서 0:False, 1:True의 bool 값으로 바꾸었다.
off = list(map(bool, map(int, input().rstrip())))

# 0번째 스위치를 누른 상태를 저장하는 리스트
on = off.copy()
on[0] = not on[0]
on[1] = not on[1]

target = list(map(bool, map(int, input().rstrip())))

# 처음부터 상태가 같은 경우 스위치를 눌러줄 필요가 없으니 0 출력
if off == target:
    print(0)
else:
    # 0번째 전구를 안눌렀을 때
    count = switch(off, 0)
    if count != -1:
        print(count)
    else:
        # 0번째 전구를 눌렀을 때
        count = switch(on, 1)
        print(count if count else -1)