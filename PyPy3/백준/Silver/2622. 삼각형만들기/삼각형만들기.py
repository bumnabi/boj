def sol(N):
    ans=0
    for i in range(N//2,N//3-1,-1):
        for j in range(i,0,-1):
            k=N-i-j 
            if k>j or i>=(j+k): break
            ans+=1 
    return ans

print( sol(int(input())) )