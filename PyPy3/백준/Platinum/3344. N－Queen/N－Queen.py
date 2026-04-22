def solve(N):
    even = list(range(2, N+1, 2))
    odd = list(range(1, N+1, 2))

    if N % 6 == 2:
        # 홀수 변형: swap(1,3), 5 to end
        odd[0], odd[1] = odd[1], odd[0]        # 1↔3
        odd.remove(5)
        odd.append(5)
    elif N % 6 == 3:
        # 짝수 변형: move 2 to end
        even.remove(2)
        even.append(2)
        # 홀수 변형: move 1,3 to end
        odd = [x for x in odd if x not in (1,3)]
        odd += [1,3]

    ans = even + odd
    for x in ans:
        print(x)

solve(int(input()))