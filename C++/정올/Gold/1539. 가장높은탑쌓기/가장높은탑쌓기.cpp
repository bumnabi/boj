#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// 벽돌 정보를 담는 구조체 (넓이, 높이, 무게, 원래 번호)
struct Brick {
    int area;
    int height;
    int weight;
    int id;
};

// 넓이 기준 내림차순 정렬을 위한 비교 함수
bool compareArea(const Brick& a, const Brick& b) {
    return a.area > b.area;
}

int main() {
    // 입출력 속도 향상
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    int N;
    cin >> N;

    vector<Brick> arr(N);
    for (int i = 0; i < N; i++) {
        cin >> arr[i].area >> arr[i].height >> arr[i].weight;
        arr[i].id = i + 1; // 1번부터 시작하는 원래 번호 저장
    }

    // 넓이 기준 내림차순 정렬 (인덱스가 작을수록 아래쪽 벽돌)
    sort(arr.begin(), arr.end(), compareArea);

    vector<int> dp_h(N, 0);      // dp_h[i] : i번째 벽돌을 가장 위에 놓았을 때의 최대 높이
    vector<int> dp_cnt(N, 1);    // dp_cnt[i] : 그때 사용된 벽돌의 개수
    vector<int> prev_idx(N, -1); // prev_idx[i] : i번째 벽돌 바로 아래에 놓인 벽돌의 인덱스

    for (int i = 0; i < N; i++) {
        int h1 = arr[i].height;
        int w1 = arr[i].weight;
        dp_h[i] = h1;

        for (int j = 0; j < i; j++) {
            int w2 = arr[j].weight;
            // 넓이는 이미 정렬로 보장되므로 무게(w2 > w1)와 최대 높이 갱신 여부만 확인
            if (w2 > w1 && dp_h[j] + h1 > dp_h[i]) {
                dp_h[i] = dp_h[j] + h1;
                dp_cnt[i] = dp_cnt[j] + 1;
                prev_idx[i] = j;
            }
        }
    }

    // 최대 높이를 만드는 가장 위쪽 벽돌의 인덱스 찾기
    int idx = max_element(dp_h.begin(), dp_h.end()) - dp_h.begin();
    cout << dp_cnt[idx] << "\n";

    // 가장 위 벽돌부터 가장 아래 벽돌까지 역추적 출력
    while (idx != -1) {
        cout << arr[idx].id << "\n";
        idx = prev_idx[idx];
    }

    return 0;
}