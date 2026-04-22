from itertools import product

code=[chr(i) for i in range(65,65+26)]
lowercase = [chr(i) for i in range(97,97+26)]

for c in product(lowercase,repeat=2):
    code.append(''.join(c))

year,cnt=map(int,input().split())
print( f'SN {year}{code[cnt-1]}')