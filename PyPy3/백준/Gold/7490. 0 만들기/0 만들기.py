def bt(idx,s):
 if idx==N:
  if eval(s.replace(' ',''))==0: print(s);
  return 
 for i in ' +-': bt(idx+1,s+i+NS[idx])
ns='123456789'
T=int(input())
for i in range(T):
 N=int(input())
 NS=ns[:N]
 bt(1,f'{NS[0]}')
 if i!=T-1: print()