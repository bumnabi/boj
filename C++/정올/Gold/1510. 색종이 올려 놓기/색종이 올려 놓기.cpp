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
        int w, h;
        cin >> w >> h;
        // 각 색종이의 가로, 세로를 오름차순으로 정렬 (sorted(map(...))와 동일)
        if (w > h) swap(w, h);
        arr[i] = {w, h};
    }

    // 색종이를 역순 정렬 (first 내림차순, 같으면 second 내림차순)
    // 뒷쪽에서, 앞쪽 방향으로 오름차순이 되도록 정렬하면, 결국 내림차순이 된다. 
    sort(arr.rbegin(), arr.rend());

    // dp[i] = i번째 색종이를 마지막으로 사용했을 때 쌓을 수 있는 최대 색종이 개수
    vector<int> dp(N, 1);

    for (int i = 0; i < N; ++i) {
        int w1 = arr[i].first;
        int h1 = arr[i].second;

        // i번째 색종이보다 크거나 같은 앞쪽 색종이 위에 쌓을 수 있는지 확인 (like LIS)
        for (int j = 0; j < i; ++j) {
            int w2 = arr[j].first;
            int h2 = arr[j].second;

            if (w1 <= w2 && h1 <= h2) {
                dp[i] = max(dp[i], dp[j] + 1);
            }
        }
    }

    // 최대값 출력
    cout << *max_element(dp.begin(), dp.end()) << '\n';

    return 0;
}