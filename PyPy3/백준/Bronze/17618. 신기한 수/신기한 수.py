#17618 신기한 수

# 주어진 수 n이 신기한 수이면 True 
def d(n):
    s = 0 
    for i in str(n):
        s+=int(i)
    
    if n%s == 0:
        return True 
    else:
        return False 

cnt = 0 
# 입력받은 수 까지의 신기한 수를 카운트
for i in range(1,int(input())+1):
    if d(i):
        cnt += 1 

print(cnt)