
def seive(n):
    pn=[True]*(n+1)
    pn[0]=False
    pn[1]=False
    for i in range(2,int((n+1)**0.5)+1):
        if not pn[i]: continue
        for j in range(2*i,n+1,i):
            pn[j]=False
    
    return [i for i in range(2,n+1) if pn[i]]

PRIMES=seive(10**5) # 40억을 충분히 커버

def is_prime(n):
  if n<2: return False
  if n in (2,3): return True
  for p in PRIMES:
    if p*p > n: break
    if n%p==0: 
      return False
  return True

def next_prime(n):
    if n<=2: return 2
    if n%2==0: n+=1
    while not is_prime(n):
      n+=2
    return n

N=int(input())
for _ in range(N):
  print(next_prime(int(input())))