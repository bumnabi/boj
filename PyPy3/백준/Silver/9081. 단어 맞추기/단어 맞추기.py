N=int(input())
for i in range(N):
    l=list(input())
    for i in range(len(l)-2,-1,-1):
        if max(l[i:]) != l[i]:
            l2=sorted(list(set(l[i:])))
            idx=l2.index(l[i])
            next_char = l2[idx+1]
            l3=sorted(l[i:])
            l3.remove(next_char)
            ans = l[:i] + [next_char] + l3
            print(''.join(ans))
            break
    else:
        print(''.join(l))
