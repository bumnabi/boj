def ROT13(m,c):
    c=ord(c)+13
    if c>ord(m):
        c-=26
    return chr(c)

s=input()
ans=''
for i in s:
    if 'A'<=i<='Z':
        ans+=ROT13('Z',i)
    elif 'a'<=i<='z':
        ans+=ROT13('z',i)
    else:
        ans+=i
print(ans)