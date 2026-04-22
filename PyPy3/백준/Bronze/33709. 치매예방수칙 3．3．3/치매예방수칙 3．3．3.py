N=int(input())
s=input()

s2=''
for c in s:
  s2 += ' ' if c in '.|#:' else c

print(sum(list(map(int,s2.split()))))