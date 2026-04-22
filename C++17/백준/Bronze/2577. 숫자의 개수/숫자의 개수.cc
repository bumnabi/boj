#include <stdio.h>

int main(void) {
    int a,b,c; 
    int answer[10]={0};
    scanf("%d %d %d",&a,&b,&c); 

    int result=a*b*c;
    while (result>0)
    {
        answer[result %10]++; 
        result/=10;
    }

    for(int i=0;i<10;i++)
        printf("%d\n",answer[i]);
	return 0;
}