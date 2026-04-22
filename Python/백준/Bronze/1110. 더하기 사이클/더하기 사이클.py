#1110 더하기 사이클, 브론즈1
n=input()

def get2(s):
    s = str( int(s[0])+int(s[1]))
    return s[-1]

n2=n
ans=0
while True:
    if len(n2)==1:
        n2='0'+n2
    n2=n2[1]+get2(n2)
    ans+=1
    #print(ans, n2)
    if int(n2)==int(n):
        break 
print(ans)