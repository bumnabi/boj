#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
typedef long long ll;

int N, M;
vector<ll> vec[1000];
ll D;
vector<ll> ans;

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);

	cin >> N >> M;
	for (int m = 0; m < M; m++) {
		for (int i = 0; i < N; i++) {
			ll x; cin >> x;
			vec[i].emplace_back(x);
		}
	}

	for (int i = 0; i < N; i++) {
		sort(vec[i].begin(), vec[i].end());
		ans.emplace_back(vec[i][M / 2]);
		for (auto& x : vec[i]) D += abs(x - ans.back());
	}

	cout << D << '\n';
	for (auto& x : ans) cout << x << ' ';
}