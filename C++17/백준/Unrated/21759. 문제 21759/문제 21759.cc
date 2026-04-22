#pragma GCC target("sse,sse2,sse3,ssse3,sse4,avx,avx2,fma")
#pragma GCC optimize("Ofast")
#pragma GCC optimize("unroll-loops")
 
#include "bits/stdc++.h"
#include "ext/rope"
 
using namespace std;
using namespace __gnu_cxx;
 
using ll = long long;
using pii = pair<int, int>;
 
int n;
int skill[200001];
ll dp1[200001], dp2[200001], dp3[200001];
vector<int> tree[200001];
ll ans = -1e18;
 
void dfs(int cur)
{
  dp1[cur] = skill[cur];
  dp2[cur] = -1e18;
 
  priority_queue<ll> pq;
 
  for (int i : tree[cur])
  {
    dfs(i);
    if (dp1[i] > 0)
    {
      dp1[cur] += dp1[i];
      dp2[cur] = max(dp2[cur], dp2[i]);
    }
    else
    {
      dp2[cur] = max(dp2[cur], dp3[i]);
    }
    pq.push(dp3[i]);
  }
 
  dp3[cur] = dp1[cur];
  ans = max(ans, dp1[cur] + dp2[cur]);
 
  while (pq.size())
  {
    auto now = pq.top();
    pq.pop();
 
    dp3[cur] = max(dp3[cur], now);
    if (pq.size()) ans = max(ans, now + pq.top());
    return;
  }
}
 
void solve()
{
  cin >> n;
  for (int i = 1; i <= n; i++)
  {
    cin >> skill[i];
    int par;
    cin >> par;
    if (par != -1) tree[par].push_back(i);
  }
 
  dfs(1);
  cout << ans;
}
 
int main()
{
#ifdef LOCAL
  freopen("input.txt", "r", stdin);
//  freopen("output.txt", "w", stdout);
#endif
  cin.tie(nullptr);
  ios::sync_with_stdio(false);
 
  solve();
}