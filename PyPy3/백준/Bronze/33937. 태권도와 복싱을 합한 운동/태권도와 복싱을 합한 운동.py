def fn(s):
    find=False
    for i,v in enumerate(s):
        if v in 'aeiou':
            find=True
        elif find:
            return s[:i]
    return ''

a=input()
b=input()

r_a=fn(a)
r_b=fn(b)

if r_a=='' or r_b=='':
    print('no such exercise')
else:
    print(r_a+r_b)