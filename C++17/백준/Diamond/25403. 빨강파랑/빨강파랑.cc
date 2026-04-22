#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;

int lazy[2020202] = { 0 };//lazy값을 저장할 배열
pair <int, int> mx[2020202], mn[2020202]; //{최댓값, 그 인덱스}, {최솟값, 그 인덱스}
int init(int s, int e, int node)
{
    if (s == e) return mx[node].second = mn[node].second = s;
    int mid = (s + e) / 2;
    return mx[node].second = mn[node].second = min(init(s, mid, node * 2), init(mid + 1, e, node * 2 + 1));
}
void pp(int s, int e, int node)
{
    if (lazy[node])
    {
        mx[node].first += lazy[node]; //트리에서의 최댓값, 최솟값이 통째로 변함. 모든 값이 변하기 때문에
        mn[node].first += lazy[node];
        if (s != e)
        {
            lazy[node * 2] += lazy[node];
            lazy[node * 2 + 1] += lazy[node];
        }
        lazy[node] = 0;
    }
}
void change(int s, int e, int node, int l, int r, int value)
{
    pp(s, e, node);
    if (e < l || r < s) return;
    if (l <= s && e <= r)
    {
        lazy[node] += value;
        pp(s, e, node);
        return;
    }
    int mid = (s + e) / 2;
    change(s, mid, node * 2, l, r, value);
    change(mid + 1, e, node * 2 + 1, l, r, value);
    mx[node] = max(mx[node * 2], mx[node * 2 + 1]);
    mn[node] = min(mn[node * 2], mn[node * 2 + 1]);
}

int main(void)
{
    ios_base::sync_with_stdio(false); cin.tie(NULL);

    vector <pair <int, int> > dots; //빨강, 파랑 점을 담을 벡터 {x,y}  앞에 N개는 빨강, 뒤에 M개는 파랑
    vector <int> X, Y; //x,y좌표를 압축하기 위한 벡터
    int N, M, W, H, x, y, i;

    cin >> N >> M >> W >> H; //입력

    for (i = 0; i < N + M; i++) //빨간점 N개, 파란점 M개
    {
        cin >> x >> y;
        dots.push_back({ x,y });

        X.push_back(x + 1);
        X.push_back(x - W);
        Y.push_back(y + 1);
        Y.push_back(y - H); //가능한 좌표 다 넣기
    }

    sort(X.begin(), X.end());
    sort(Y.begin(), Y.end());
    X.erase(unique(X.begin(), X.end()), X.end()); //X에서 중복되는 값들을 제거
    Y.erase(unique(Y.begin(), Y.end()), Y.end()); //Y에서 중복되는 값들을 제거

    //여기까지 값/좌표 압축

    int A = X.size(), B = Y.size(); //X좌표 개수, Y좌표 개수

    vector <vector <pair <pair <int, int>, int> > > query(A + 1); //query[idx][a]={{x,y},value}: x좌표 idx를 처리할 때 a번째 더하거나 빼야한는 값이 x부터 y까지 value만큼 더해야 한다.
    for (i = 0; i < N; i++) //빨간색 처리
    {
        int sx = lower_bound(X.begin(), X.end(), dots[i].first - W) - X.begin(); //dots[i]의 x좌표 - W 이상 인덱스
        int ex = upper_bound(X.begin(), X.end(), dots[i].first) - X.begin() - 1; //dots[i]의 x좌표 이하 인덱스
        int sy = lower_bound(Y.begin(), Y.end(), dots[i].second - H) - Y.begin(); //dots[i]의 y좌표 - H 이상 인덱스
        int ey = upper_bound(Y.begin(), Y.end(), dots[i].second) - Y.begin() - 1; //dost[i]의 y좌표 이하 인덱스

        query[sx].push_back({ {sy,ey}, 1 }); //시작점에는 1 더하기 
        query[ex + 1].push_back({ {sy,ey},-1 }); //끝점에는 1 빼기
    }
    for (i = N; i < N + M; i++) //파란색 처리
    {
        int sx = lower_bound(X.begin(), X.end(), dots[i].first - W) - X.begin(); //dots[i]의 x좌표 - W 이상 인덱스
        int ex = upper_bound(X.begin(), X.end(), dots[i].first) - X.begin() - 1; //dots[i]의 x좌표 이하 인덱스
        int sy = lower_bound(Y.begin(), Y.end(), dots[i].second - H) - Y.begin(); //dots[i]의 y좌표 - H 이상 인덱스
        int ey = upper_bound(Y.begin(), Y.end(), dots[i].second) - Y.begin() - 1; //dost[i]의 y좌표 이하 인덱스

        query[sx].push_back({ {sy,ey}, -1 }); //시작점에는 1 빼기
        query[ex + 1].push_back({ {sy,ey},1 }); //끝점에는 1 더하기
    }
    //스위핑 준비 끝

    //세그트리 시작
    init(1, B, 1); //세그트리 만들기
    int ans = 0, ansx, ansy;
    for (i = 0; i < A; i++)
    {
        int n = query[i].size();
        for (int j = 0; j < n; j++)
            change(1, B, 1, query[i][j].first.first + 1, query[i][j].first.second + 1, query[i][j].second); //이 구간에 더해주기
        pair <int, int> temp;
        if (abs(mx[1].first) > abs(mn[1].first)) temp = mx[1]; //최댓값의 절댓값이 더 크면
        else temp = mn[1]; //최솟값의 절댓값이 더 크면

        if (abs(temp.first) > ans)
        {
            ans = abs(temp.first);
            ansx = X[i];
            ansy = Y[temp.second - 1];
        }
    }
    cout << ans << "\n" << ansx << ' ' << ansy;
}
