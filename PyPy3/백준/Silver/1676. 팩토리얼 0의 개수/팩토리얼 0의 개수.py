a=int(input())
def cnt5(n):
    rtn=0
    i=5
    while n>=i:
        rtn+=n//i
        i*=5
    return rtn
print(cnt5(a))
