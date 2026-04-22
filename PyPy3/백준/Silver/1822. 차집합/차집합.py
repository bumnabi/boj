def mii():
    return map(int,input().split())

N,M=mii()
ans=sorted(list(set(mii())-set(mii())))
print(len(ans))
print(*ans)