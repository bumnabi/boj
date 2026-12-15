#include <iostream>
#include <vector>
#include <cstdlib> // abs() 함수 사용

using namespace std;

int main() {
    // 입출력 속도 향상
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    // 1. 입력 처리
    int N;
    if (!(cin >> N)) return 0;

    vector<int> weights(N);
    int max_weight = 0; // 추들로 만들 수 있는 최대 무게
    for (int i = 0; i < N; ++i) {
        cin >> weights[i];
        max_weight += weights[i];
    }

    int M;
    cin >> M;
    vector<int> queries(M);
    for (int i = 0; i < M; ++i) {
        cin >> queries[i];
    }

    // dp[i][w]: i번째 추까지 고려했을 때 무게 w를 측정할 수 있는지 여부
    vector<vector<bool>> dp(N + 1, vector<bool>(max_weight + 1, false));
    dp[0][0] = true; // 추를 하나도 사용하지 않으면 0g 측정 가능

    // 2. DP 테이블 채우기
    for (int i = 0; i < N; ++i) {
        int cur_w = weights[i];
        for (int w = 0; w <= max_weight; ++w) {
            if (dp[i][w]) {
                dp[i + 1][w] = true;                  // 추를 사용하지 않음
                dp[i + 1][w + cur_w] = true;          // 구슬 반대편에 올림
                dp[i + 1][abs(w - cur_w)] = true;     // 구슬과 같은 편에 올림
            }
        }
    }

    // 3. 구슬 무게 확인 및 출력
    for (int i = 0; i < M; ++i) {
        int q = queries[i];
        if (q <= max_weight && dp[N][q]) {
            cout << 'Y';
        } else {
            cout << 'N';
        }

        if (i < M - 1) {
            cout << ' ';
        }
    }
    cout << '\n';

    return 0;
}