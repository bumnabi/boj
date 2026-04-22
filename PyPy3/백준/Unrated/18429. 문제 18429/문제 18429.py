#18429 근손실, 실버3
DEBUG=False
n,k=map(int,input().split())
arr = list(map(int,input().split()))

#조건을 만족하는 운동 리스트를 출력하기 위한 용도
if DEBUG: exe_list = []

#주어진 운동 리스트로 500Kg을 유지하는 경우의 수를 구한다.
#return 값은 운동의 수 
def back_tracking(exercises,weight ):

    #if DEBUG: print(f'dfs ({exercises})')
    if not exercises:
        if DEBUG: print('>>', exe_list) #조건을 만족하는 운동 리스트 출력
        return 1 
    
    ans=0
    weight -= k
    for day in range(len(exercises)):
        #500kg을 넘는 경우 
        if exercises[day] + weight >= 500:
            new_weight = exercises[day] + weight

            #현재 운동은 리스트에서 빼고 재귀호출한다. 
            temp = exercises.pop(day)
            if DEBUG: exe_list.append(temp)
            ans += back_tracking( exercises, new_weight)
            if DEBUG: exe_list.pop()
            #임시로 꺼낸 운동을 다시 넣고 계속 탐색
            exercises.insert(day,temp)

    return ans 

print(back_tracking(arr,500))
