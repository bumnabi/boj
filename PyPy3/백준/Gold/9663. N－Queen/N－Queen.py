#9663 N-Queen, 골드4
DEBUG=False
if DEBUG: loop_count = 0 
n=int(input())

#arr에 저장된 값 의미 
#idx는 row, value는 col 의미 
#예를들어 [1,3,0,2] 라면 아래와 같이 queen이 배치되어 있다는 의미이다. 
# 0,1,0,0 
# 0,0,0,1
# 1,0,0,0
# 0,0,1,0 
arr = [0]*n

#주어진 row 위쪽 row를 검사하여 
#해당 row의 value에 해당하는 col에 queen이 배치가능한지 판단한다.
#이전 row의 같은 col에 queen이 있으면 False 
#이전 row 좌우 대각선을 탐색해서 queen이 있으면 False 
def is_possible(row):
    if DEBUG: global loop_count 
    for r2 in range(row):
        if DEBUG: loop_count += 1
        #같은 col에 queen이 있는지 검사.value가 같다면 같은 col에 이미 queen이 있다는 의미         
        if arr[row] == arr[r2]:
            return False 

        #좌우 대각선에 queen이 있는지 검사 
        if row-r2 == abs(arr[row]-arr[r2]):
            return False 
        
    return True 

#주어진 row로 부터 모든 경우의 수를 구한다.
def dfs(row):
    if row == n:
        if DEBUG: print('>>', arr) #arr에는 n개의 queen이 배치가능한 경우의 수가 저장
        return 1 
    
    ans=0
    #주어진 row의 모든 col에 queen을 배치하고 가능한 경우를 탐색한다. 
    for col in range(n):
        arr[row]=col 

        #해당 row,col에 queen배치가 가능하면 
        if is_possible(row):
            #다음 row를 검사
            ans+=dfs(row+1)

    return ans 

print(dfs(0))
if DEBUG: print('total loop :',loop_count)