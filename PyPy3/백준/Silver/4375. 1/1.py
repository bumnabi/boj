import sys
sys.setrecursionlimit(10000)

def isall_1(s):
    for i in s:
        if i!='1': 
            return False
    return True

def solve(length, olrim,n):
    for i in range(0,10):
        n2=str( i*n + olrim)
        if isall_1(n2): return length+len(n2)-1
        if n2[-1]=='1':
            return solve(length+1, int(n2[:-1]), n)

    return False

while True:
    try:
        print(solve(1,0,int(input())))
    except:
        break