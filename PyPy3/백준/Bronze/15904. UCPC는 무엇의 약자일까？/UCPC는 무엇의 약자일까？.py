T='UCPC'
s=input()
i=0
for a in s:
    if a==T[i]:
        i+=1
        if i==4:
            print('I love UCPC') 
            break
else:
    print('I hate UCPC')