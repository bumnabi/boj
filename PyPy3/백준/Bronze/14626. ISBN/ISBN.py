s=input()

multi=0
t=0
for i in range(0,len(s)-2,2):
    if s[i]=='*':
        multi=1
        t=t+int(s[i+1])*3
    elif s[i+1]=='*':
        multi=3
        t=t+int(s[i])
    else:
        t=t+int(s[i])+int(s[i+1])*3

target=(10- (t+int(s[-1]))%10)
for i in range(10):
    if target%10==(i*multi)%10:
        print(i)
        break