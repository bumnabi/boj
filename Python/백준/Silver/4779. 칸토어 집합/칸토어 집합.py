#4779 칸토어 집합, 실버3

def fn(n):
    if n == 1:
        return '-'
    
    n = n//3
    ans = ''
    ans += fn(n)
    ans += ' '*n 
    ans += fn(n)

    return ans

while True:
    try:
        n=int(input())
        print(fn(3**n))
    except:
        break
