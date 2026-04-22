def cal(s, ma):
    v = [0] * (ma + 1)

    t = 0
    i = 0
    while i < len(s):
        if i + 1 < len(s) and s[i] == '(' and s[i + 1] == ')':
            v[t] += 1
            i += 1
        elif s[i] == '(':
            t += 1
        else:
            t -= 1
        i += 1

    for i in range(ma):
        v[i + 1] += v[i] // 2
        v[i] %= 2

    v.reverse()
    return v

def solve():
    s1 = input().strip()
    s2 = input().strip()
    ma = max(len(s1), len(s2))
    v1 = cal(s1, ma)
    v2 = cal(s2, ma)
    
    if v1 == v2:
        print('=')
    else:
        print('<' if v1 < v2 else '>')

def main():
    tc = int(input().strip())
    for _ in range(tc):
        solve()

if __name__ == "__main__":
    main()
