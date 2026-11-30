#include <iostream>
#include <vector>
#include <queue>
#include <unordered_set>

using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    long long L;
    int N, K;
    if (!(cin >> L >> N >> K)) return 0;

    vector<long long> light(N);
    for (int i = 0; i < N; ++i) {
        cin >> light[i];
    }

    // K가 켜진 가로등 수 이하라면 어두운 정도가 모두 0
    if (K <= N) {
        for (int i = 0; i < K; ++i) {
            cout << 0 << '\n';
        }
        return 0;
    }

    unordered_set<long long> visited;
    visited.reserve(K); // 리해싱 오버헤드 방지

    queue<pair<long long, int>> Q;
    vector<int> ans;
    ans.reserve(K);

    // 초기 가로등 N개 처리 (어두운 정도 = 0)
    for (long long pos : light) {
        visited.insert(pos);
        Q.push({pos, 0});
        ans.push_back(0);
    }

    // 다중 시작점 BFS
    while (!Q.empty() && (int)ans.size() < K) {
        auto [idx, dark] = Q.front();
        Q.pop();

        int next_dark = dark + 1;
        long long next_pos[2] = {idx - 1, idx + 1};

        for (long long nd : next_pos) {
            if (nd >= 0 && nd <= L && visited.find(nd) == visited.end()) {
                visited.insert(nd);
                ans.push_back(next_dark);
                if ((int)ans.size() == K) {
                    break;
                }
                Q.push({nd, next_dark});
            }
        }
    }

    for (int d : ans) {
        cout << d << '\n';
    }

    return 0;
}