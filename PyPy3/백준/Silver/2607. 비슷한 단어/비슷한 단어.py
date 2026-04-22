def diff(A,B):
    only_is_in_A=0
    for v in A:
        if v in B:
            B.remove(v)
        else:
            only_is_in_A+=1 

    if only_is_in_A<=1 and len(B) <=1: 
        return True 
    return False

N=int(input())
A=input()

answer=0
for _ in range(N-1):
    B=list(input())
    if diff(A,B):answer+=1 
print(answer)