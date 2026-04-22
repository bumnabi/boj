#14696 딱지놀이, 브론즈1
def calc(l):
    v = [0,1,101,10101,10101*100+1]
    ans = 0 
    for i in l:
        ans += v[i] 
    return ans 

n=int(input())

for i in range(n):
    a = calc(list(map(int,input().split()))[1:])
    b = calc(list(map(int,input().split()))[1:])

    if a < b:
        print('B')
    elif a > b:
        print('A')
    else:
        print('D')