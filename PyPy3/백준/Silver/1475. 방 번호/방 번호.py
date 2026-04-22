l=[0]*10
s=input()
for i in s:
    l[int(i)]+=1
l[6],l[9]=0,l[6]+l[9]
print(max(max(l[:9]),l[9]//2 + l[9]%2))