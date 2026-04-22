#31963 두배,골드 4
N = int(input())
a = list(map(int, input().split()))
mul = [0] * 250001

# x < y 경우
# x에 몇번까지 *2를 해도 x <= y 상태인지 값을 구한다.
# 예를 들어 x,y = 1, 7 이라면 *2를 두번하면 
# x,y = 4,7이고, 3번하면 8,7로 x가 더 커진다. 
# x에 두번까지 *2를 해도 y는 영향이 없기 때문에 -를 붙여서 -2 값을 리턴한다.
def getmargin(x,y):
    # x에 *2를 해서 y보다 커질때까지의 회수를 카운트한다.
    # 구하는 값은 y보다 커지기 직전까지의 회수를 구하기 때문에 
    # +1은 커지지 않을때만 해준다.
    count = 0
    while True:
        x = x *2
        if x > y:
            break
        count += 1

    return -count 

#x > y 경우
#y에 몇번 *2를 해야 크거나 같아지는지 구한다. 
def getmul(x, y):
    count = 0
    while x > y:
        y = y *2
        count += 1

    return count 

for i in range(1, N):
    if a[i - 1] < a[i]:
        mul[i] = getmargin(a[i - 1], a[i])
    else:
        mul[i] = getmul(a[i - 1], a[i])

#print('1--',mul[:N+1])
ans = 0

for i in range(1, N):
    if mul[i] > 0:
        ans += mul[i]
        mul[i + 1] += mul[i]

#print('2--',mul[:N+1])

print(ans)
