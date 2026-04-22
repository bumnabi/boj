import math

def sol(n,k):
    cnt=0
    array = [True for i in range(n+1)] 
    for i in range(2, n+1):
        if array[i] == True: 
            cnt+=1
            if cnt==k: return i 
            for j in range(2*i,n+1,i):
                if array[j]:
                    array[j]= False
                    cnt+=1 
                    if cnt==k: return j 

    return -1

n,k=map(int,input().split())
print(sol(n,k))
