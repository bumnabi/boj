#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int main() {
    // 입출력 속도 향상
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int N; // 동전의 종류 수
    cin >> N;

    vector<int> coins(N); // 각 동전의 단위를 저장할 벡터
    for (int i = 0; i < N; i++) {
        cin >> coins[i];
    }

    int W; // 목표 잔돈 금액
    cin >> W;

    // 불가능한 상태를 표현하기 위한 충분히 큰 값 (오버플로우 방지를 위해 1e9 사용)
    const int INF = 1e9;

    // dp[i]: 금액 i를 만들기 위해 필요한 최소 동전 개수
    // 모든 값을 INF로 초기화
    vector<int> dp(W + 1, INF);

    // 0원을 만드는 데 필요한 동전 개수는 0개
    dp[0] = 0;

    // 각 동전 단위를 하나씩 순회하며 DP 테이블 갱신
    for (int i = 0; i < N; i++) {
        int coin = coins[i];

        // 현재 동전(coin)을 사용하여 만들 수 있는 금액(coin ~ W)을 오름차순으로 탐색
        // (동전 개수가 무한하므로 같은 동전을 여러 번 중복 사용 가능)
        for (int j = coin; j <= W; j++) {
            // 이전 금액(j - coin)을 만들 수 있는 경우에만 최소 개수 갱신
            if (dp[j - coin] != INF) {
                dp[j] = min(dp[j], dp[j - coin] + 1);
            }
        }
    }

    // 목표 금액 W를 만들 수 없는 경우 "impossible", 가능하면 최소 개수 출력
    if (dp[W] == INF) {
        cout << "impossible\n";
    } else {
        cout << dp[W] << "\n";
    }

    return 0;
}