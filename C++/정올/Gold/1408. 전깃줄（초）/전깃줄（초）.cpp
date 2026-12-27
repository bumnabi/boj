#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int main() {
    // 빠른 입출력 설정
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    if (!(cin >> N)) return 0;

    vector<pair<int, int>> arr(N);
    for (int i = 0; i < N; ++i) {
        cin >> arr[i].first >> arr[i].second;
    }

    // A번호 기준 오름차순 정렬 (같으면 B번호 오름차순)
    sort(arr.begin(), arr.end());

    // i번째 전선의 LIS 개수를 카운트
    // i번째 전선보다 A번호도 작고, B번호도 작은 전선 중 가장 큰 dp값 + 1 (like LIS)
    vector<int> dp(N, 1);

    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < i; ++j) {
            if (arr[i].first > arr[j].first && arr[i].second > arr[j].second) {
                dp[i] = max(dp[i], dp[j] + 1);
            }
        }
    }

    // 전체 개수 - 최대값 = 제거할 전선 수
    cout << N - *max_element(dp.begin(), dp.end()) << '\n';

    return 0;
}