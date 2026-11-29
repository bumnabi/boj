#include <iostream>
#include <vector>
#include <queue>
#include <algorithm>

using namespace std;

struct  node
{
	int y,x,day;
};

int main() {
	int W,H;
	//입력
	cin>>W>>H;
	vector<vector<int>> arr(H,vector<int>(W,0));
	for(int y=0; y<H ; y++)
	{
		for(int x=0; x<W; x++)
		{
			cin>>arr[y][x];
		}
	}

	//시작 위치 찾기
	queue<node> Q;
	for(int y=0; y<H ; y++)
	{
		for(int x=0; x<W; x++)
		{
			if(arr[y][x]==1)
			{
				Q.push({y,x,0});
			}
		}
	}

	//bfs 탐색
	int dirs[4][2]={ {-1,0},{1,0},{0,-1},{0,1}};
	int dy,dx,ny,nx,max_day=0;
	while(!Q.empty())
	{
		node cur=Q.front();
		Q.pop();
		max_day=cur.day; 

		for(int i=0;i<4;i++)
		{
			ny=cur.y+dirs[i][0];
			nx=cur.x+dirs[i][1];
			if( 0<=ny&&ny<H && 0<=nx&&nx<W && arr[ny][nx]==0)
			{
				Q.push({ny,nx,cur.day+1});
				arr[ny][nx]=1;
			}
		}
	}

	//안익은 토마토 개수
	int cout_tomato=0;
	for(int y=0; y<H ; y++)
	{
		for(int x=0; x<W; x++)
		{
			// cout<<arr[y][x]<<" ";
			if(arr[y][x]==0)
			{
				cout_tomato+=1;
			}
		}
		// cout<<"\n";
	}
	
	//결과 출력
	int ans=max_day;
	if(cout_tomato)
	{
		ans=-1;
	}
	cout<<ans;

	return 0;
}