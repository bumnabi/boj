s=input()

vowel=[]
for i in range(len(s)-1,-1,-1):
    if s[i] in 'aeiou':
        vowel.append(i+1)
        if len(vowel)==2: break

if s[-1] not in 'nsaeiou':
    if len(vowel)==0:
        print(-1)
    else:
        print(vowel[0])
else:
    if len(vowel)<=1:
        print(-1)
    else:
        print(vowel[1])