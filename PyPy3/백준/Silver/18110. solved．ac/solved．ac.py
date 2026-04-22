import sys

def roundUp(x):
    if (x - int(x)) >= 0.5:
        return int(x)+1
    else:
        return int(x)

R=sys.stdin.readline
N=int(R().strip())

arr=[int(R().strip()) for _ in range(N)]
arr.sort()

cnt=roundUp(N*0.15)

if N==0:
    print(0)
else:
    if cnt==0:
        s=sum(arr)
        l=N
    else:
        s=sum(arr[cnt:-cnt])
        l=len(arr[cnt:-cnt])
    print(roundUp(s/l))