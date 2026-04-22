#14697 방 배정하기, 브론즈2
import sys

n = int(sys.stdin.readline().rstrip())
arr=[0]*10001

for i in range(n):
    n = int(sys.stdin.readline().rstrip())
    arr[n]+=1 

for i in range(1,10001):
    for j in range(arr[i]):
        print(i)