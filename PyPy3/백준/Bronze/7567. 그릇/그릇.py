arr=input()
ans=10
prev=arr[0]

for i in arr[1:]:
    if i==prev:
        ans+=5
    else:
        ans+=10 
    
    prev=i 

print(ans)