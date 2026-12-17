#include <iostream>
#include <vector>

using namespace std;

int main() {
    // 빠른 입출력 설정
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    // 최대 연속된 좌석 40개까지의 경우의 수를 일괄 계산
    int dp[41] = {0};

    // 좌석 0자리일 때 모두 앉지 않는 방법은 1가지
    // 좌석 1자리일 때는 1가지 방법
    dp[0] = 1;
    dp[1] = 1;

    // 좌석 i자리일 때 앉는 방법은
    // i-2 상태에서 (i, i-1) 자리를 바꿔 배치하는 방법 +
    // i-1 상태에서 i 자리를 그대로 배치하는 방법
    // 즉, dp[i] = dp[i-2] + dp[i-1]
    for (int i = 2; i <= 40; i++) {
        dp[i] = dp[i - 2] + dp[i - 1];
    }

    int N, M;
    cin >> N >> M;

    // 고정석 양 끝에 가상의 벽(0과 N+1)을 추가하여 구간 계산 통일
    vector<int> fixed;
    fixed.push_back(0);
    for (int i = 0; i < M; i++) {
        int seat;
        cin >> seat;
        fixed.push_back(seat);
    }
    fixed.push_back(N + 1);

    // 고정석 사이사이의 연속된 길이를 구하여 곱의 법칙으로 경우의 수 계산
    int ans = 1;
    for (int i = 1; i < fixed.size(); i++) {
        int cnt = fixed[i] - fixed[i - 1] - 1;
        ans *= dp[cnt];
    }

    cout << ans << "\n";

    return 0;
}