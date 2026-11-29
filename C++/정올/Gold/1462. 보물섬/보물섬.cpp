#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <algorithm>


using namespace std;

struct Node{
    int y;
    int x;
    int h;
};

int dy[4]={-1,1,0,0};
int dx[4]={0,0,-1,1};
vector <string> arr;

int bfs(int sy,int sx,int H, int W)
{
    // int visited[H][W]={0,};
	vector<vector<int>> visited(H, vector<int>(W, 0));
    queue<Node> Q;
    Q.push({sy,sx,0});
    visited[sy][sx]=1;
    int max_h=0;

    while(!Q.empty())
    {
       Node cur=Q.front();
	   Q.pop();

       max_h=cur.h;
       for(int i=0;i<4;i++)
       {
			int ny=cur.y+dy[i];
			int nx=cur.x+dx[i];

			if(0<=ny && ny<H && 0<=nx && nx<W && visited[ny][nx]==0 && arr[ny][nx]=='L')
			{
				visited[ny][nx]=1;
				Q.push({ny,nx,cur.h+1});
			}
		}
    }

    return max_h;

}


int main() {

	// 빠른 입출력 설정
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    int W,H;
    cin>>H>>W;
	arr.resize(H);
    for(int i=0;i<H;i++)
    {
        cin>>arr[i];
    }
    int ans=0;

    for(int y=0;y<H;y++)
    {
        for(int x=0;x<W;x++)
        {
            if(arr[y][x]=='L')
            {
                ans=max(ans,bfs(y,x,H,W));
            }
        }
    }

	cout<<ans;
	return 0;
}