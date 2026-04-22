from collections import Counter

def remove_bowel(s):
    r=''
    for i in s:
        if i not in 'aeiou':
            r+=i
    return r

_,a,b=int(input()),input(),input()
x=a[0]==b[0] and a[-1]==b[-1]
y=Counter(a)==Counter(b)
z=remove_bowel(a)==remove_bowel(b)
print( 'YES' if x and y and z else 'NO' )