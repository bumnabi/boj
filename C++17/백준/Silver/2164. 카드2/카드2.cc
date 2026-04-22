#include <iostream>
#include <queue>

int main() {
    int N;
    std::cin >> N;

    std::queue<int> q;

    // 1부터 N까지 카드 큐에 삽입
    for (int i = 1; i <= N; ++i) {
        q.push(i);
    }

    // 카드가 1장 남을 때까지 반복
    while (q.size() > 1) {
        q.pop(); // 제일 위 카드 제거
        q.push(q.front()); // 다음 카드 맨 뒤로 이동
        q.pop(); // 앞에 있던 카드를 다시 제거
    }

    // 마지막 카드 출력
    std::cout << q.front() << '\n';

    return 0;
}
