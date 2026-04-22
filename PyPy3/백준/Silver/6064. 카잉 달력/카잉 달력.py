#brute force : timeout
def fn1(m,n,x1,y1):
    x=y=1
    for i in range(1,m*n+1):
        if x==x1 and y==y1:
            return i
        x+=1 
        y+=1
        if x > m: x=1 
        if y > n: y=1 
    return -1 

#계산하면 훨씬 빠르다
def fn2(m,n,x1,y1):
    for x in range(max(m,n)+1):
        cnt = x*m+x1
        y=(cnt%n)

        if y==0: y=n 
        if y==y1: return cnt
    return -1

#검증 코드 
# m=3
# n=6
# l = [0]*(m*n+1)
# for x in range(1,m+1):
#     for y in range(1,n+1):
#         ret = fn2(m,n,x,y)
#         if -1 != ret:
#             l[ret] = (x,y)

# for i in range(len(l)):
#     if l[i]!=0: print(l[i])

#입력 및 출력
for i in range(int(input())):
    m,n,x1,y1=map(int,input().split())
    print(fn2(m,n,x1,y1))