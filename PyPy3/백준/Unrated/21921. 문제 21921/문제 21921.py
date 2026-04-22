#21921 블로그  
#실버3
n,x = map(int,input().split())
v = list(map(int,input().split()))

sw = sum(v[:x])
max1 = sw 
count=1
for i in range(x,n):
    #print('sw', sw,v[i-k],v[i], sw - v[i-1] + v[i])
    sw = sw - v[i-x] + v[i]

    if sw == max1:
        count += 1 
    elif sw > max1:
        count = 1 
        max1 = sw 

if max1:
    print(max1)
    print(count)
else:
    print('SAD')