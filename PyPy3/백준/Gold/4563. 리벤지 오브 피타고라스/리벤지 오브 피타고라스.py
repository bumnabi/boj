# 4563번 리벤지 오브 피타고라스
# 수학 : https://lighter.tistory.com/249
'''
접근 방법:
a*a = (c-b)(c+b)
a*a를 나누는 k = c-b가 있다고 하자
k는 a까지의 범위를 가짐
(a*a//k - k)//2 = b
'''
def solve(a):
    cnt = 0
    for k in range(1, a):
        if (a*a) % k == 0 and ((a*a)//k - k) % 2 == 0:
            b = ((a*a)//k - k)//2
            if b <= a:
                break
            cnt += 1
    return cnt
def main():
    while True:
        a = int(input())
        if a == 0:
            return
        print(solve(a))

main()