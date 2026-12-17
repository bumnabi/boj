#include <iostream>
#include <vector>
#include <algorithm> // max() 함수 사용을 위해 포함

using namespace std;

int main() {
    // 입출력 속도 향상을 위한 설정
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    // 1. 입력 처리
    int N;
    cin >> N; // 계단의 총 개수 입력

    // 1번 인덱스부터 사용하기 위해 크기를 N + 1로 설정하고 0으로 초기화
    vector<int> stair(N + 1, 0);
    for (int i = 1; i <= N; i++) {
        cin >> stair[i]; // 각 계단의 점수 입력
    }

    // 2. DP 테이블 초기화
    // dp[i]: i번째 계단을 '반드시 밟고' 도달했을 때 얻을 수 있는 최대 점수
    vector<int> dp(N + 1, 0);

    // 3. 초기값(Base Case) 설정
    dp[1] = stair[1]; // 1번째 계단의 최댓값은 1번 계단 점수
    if (N >= 2) {     // N=1일 때 인덱스 범위 초과를 방지하기 위한 예외 처리
        dp[2] = stair[1] + stair[2]; // 계단 점수는 자연수이므로 1번, 2번을 모두 밟는 것이 항상 최대
    }

    // 4. 점화식 계산 (3번째 계단부터 N번째 계단까지)
    for (int i = 3; i <= N; i++) {
        // 경우 1: 두 칸 전(i-2)에서 바로 두 계단 올라오는 경우 (i-1 계단은 밟지 않음)
        int a = dp[i - 2] + stair[i];

        // 경우 2: 한 칸 전(i-1)에서 올라오는 경우 (3연속 금지이므로 반드시 i-3 -> i-1 -> i 순서여야 함)
        int b = dp[i - 3] + stair[i - 1] + stair[i];

        // 두 가지 경우 중 더 큰 점수를 현재 계단(i)의 최댓값으로 저장
        dp[i] = max(a, b);
    }

    // 5. 결과 출력
    cout << dp[N] << "\n"; // 마지막 도착 계단(N번째 계단)의 최대 점수 출력

    return 0;
}