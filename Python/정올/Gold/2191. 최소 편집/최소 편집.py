import sys

def solve():
    input = sys.stdin.readline

    # 1. 입력 처리: 문자열 a(길이 N), 문자열 b(길이 M)
    line1 = input().split()
    if not line1:
        return
    n, a = int(line1[0]), line1[1]

    line2 = input().split()
    m, b = int(line2[0]), line2[1]

    # 2. (N+1) x (M+1) 크기의 2차원 DP 테이블 생성
    # dp[i][j]: a의 앞 i글자를 b의 앞 j글자로 바꾸는 데 필요한 최소 연산 횟수
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # 3. 기저 조건(초기화)
    for i in range(1, n + 1):
        dp[i][0] = i  # a의 앞 i글자를 모두 삭제
    for j in range(1, m + 1):
        dp[0][j] = j  # b의 앞 j글자를 모두 삭제 (= a에 삽입)

    # 4. DP 테이블 채우기
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                # 두 문자가 같으면 추가 연산 없이 이전 상태 그대로 유지
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # 두 문자가 다르면 세 가지 연산 중 최솟값 + 1
                dp[i][j] = min(
                    dp[i - 1][j],      # i 삭제
                    dp[i][j - 1],      # j 삭제
                    dp[i - 1][j - 1]   # 치환
                ) + 1

    # 5. 최소 편집 횟수 출력
    print(dp[n][m])

    # ==========================================================
    # [디버깅용] 아래 블록의 주석을 해제하면 최적 변환 경로와 공통 문자열 출력
    # ==========================================================
    # i, j = n, m
    # matched = []   # 연산 없이 그대로 유지된 공통 문자
    # align_a = []   # 정렬된 문자열 a
    # align_b = []   # 정렬된 문자열 b
    # ops = []       # 연산 기록 (. : 일치, R : 치환, D : i 삭제, I : j 삭제/삽입)
    
    # while i > 0 or j > 0:
    #     # 1) 일치 (비용 0)
    #     if i > 0 and j > 0 and a[i - 1] == b[j - 1] and dp[i][j] == dp[i - 1][j - 1]:
    #         matched.append(a[i - 1])
    #         align_a.append(a[i - 1])
    #         align_b.append(b[j - 1])
    #         ops.append('.')
    #         i -= 1
    #         j -= 1
    #     # 2) 치환 (비용 +1)
    #     elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:
    #         align_a.append(a[i - 1])
    #         align_b.append(b[j - 1])
    #         ops.append('R')
    #         i -= 1
    #         j -= 1
    #     # 3) i 삭제 (비용 +1)
    #     elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
    #         align_a.append(a[i - 1])
    #         align_b.append('-')
    #         ops.append('D')
    #         i -= 1
    #     # 4) j 삭제 / a에 삽입 (비용 +1)
    #     else:
    #         align_a.append('-')
    #         align_b.append(b[j - 1])
    #         ops.append('I')
    #         j -= 1
    
    # # 뒤에서부터 추적했으므로 역순으로 뒤집기
    # matched.reverse()
    # align_a.reverse()
    # align_b.reverse()
    # ops.reverse()
    
    # print("유지된 공통 문자:", "".join(matched))
    # print("정렬 a :", " ".join(align_a))
    # print("정렬 b :", " ".join(align_b))
    # print("연산   :", " ".join(ops))


if __name__ == "__main__":
    solve()