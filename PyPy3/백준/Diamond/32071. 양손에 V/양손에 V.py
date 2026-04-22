def solve():
    n, m = map(int, input().split())
    p = [input().strip() for _ in range(n)]

    # 배열 초기화
    MAX=4010
    L = [[0] * MAX for _ in range(MAX)]
    R = [[0] * MAX for _ in range(MAX)]
    C = [[0] * MAX for _ in range(MAX)]
    M = [[0] * MAX for _ in range(MAX)]
    DR = [[0] * MAX for _ in range(MAX)]
    DL = [[0] * MAX for _ in range(MAX)]
    AR = [0] * (10100)
    AL = [0] * (10100)
    BR = [0] * (10100)
    BL = [0] * (10100)

    EM, OM = 0, 0

    # L, R, C 배열 계산
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if p[i - 1][j - 1] == '1':
                L[i][j] = L[i - 1][j - 1] + 1
                R[i][j] = R[i - 1][j + 1] + 1 if j + 1 <= m else 1
                C[i][j] = L[i][j] + R[i][j] - 1
                if (i + j) % 2 == 0:
                    EM = max(EM, C[i][j])
                else:
                    OM = max(OM, C[i][j])

    # M 배열 계산
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            M[i][j] = max(M[i - 1][j], M[i - 1][j - 1], M[i - 1][j + 1] if j + 1 <= m else 0, C[i][j])

    res = EM + OM

    # DL, DR, AL, AR, BL, BR 계산
    for i in range(n, 0, -1):
        for j in range(1, m + 1):
            if p[i - 1][j - 1] == '1':
                DL[i][j] = max(L[i][j], DL[i + 1][j - 1] + 1 if j - 1 >= 1 else 1)
                DR[i][j] = max(R[i][j], DR[i + 1][j + 1] + 1 if j + 1 <= m else 1)

                AL[j - i + n] = max(AL[j - i + n], DL[i][j])
                AR[i + j] = max(AR[i + j], DR[i][j])

                BL[j - i + n] = max(BL[j - i + n], C[i][j])
                BR[i + j] = max(BR[i + j], C[i][j])

    # AL, BR, AR, BL 업데이트
    for i in range(2, n + m + 1):
        AL[i] = max(AL[i], AL[i - 1])
        BR[i] = max(BR[i], BR[i - 1])

    for i in range(n + m - 1, 0, -1):
        AR[i] = max(AR[i], AR[i + 1])
        BL[i] = max(BL[i], BL[i + 1])

    # 최종 결과 계산
    for i in range(1, n + m + 1):
        res = max(res, AL[i] + BL[i + 1])
        res = max(res, AR[i] + BR[i - 1])

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            res = max(res, C[i][j] + M[i - 1][j])

    print(res)

if __name__ == "__main__":
    solve()
