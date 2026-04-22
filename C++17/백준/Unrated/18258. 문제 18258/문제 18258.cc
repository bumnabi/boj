#include <iostream>
#include <queue>
#include <string>

int main() {
    std::ios::sync_with_stdio(false); // C, C++ 입출력 동기화 해제
    std::cin.tie(nullptr); // cin과 cout의 tie 해제 → 속도 향상

    int N;
    std::cin >> N;

    std::queue<int> q;

    while (N--) {
        std::string cmd;
        std::cin >> cmd;

        if (cmd == "push") {
            int x;
            std::cin >> x;
            q.push(x); // 큐에 원소 추가
        }
        else if (cmd == "pop") {
            if (q.empty()) std::cout << -1 << '\n';
            else {
                std::cout << q.front() << '\n';
                q.pop(); // 앞 원소 제거
            }
        }
        else if (cmd == "size") {
            std::cout << q.size() << '\n';
        }
        else if (cmd == "empty") {
            std::cout << (q.empty() ? 1 : 0) << '\n';
        }
        else if (cmd == "front") {
            if (q.empty()) std::cout << -1 << '\n';
            else std::cout << q.front() << '\n';
        }
        else if (cmd == "back") {
            if (q.empty()) std::cout << -1 << '\n';
            else std::cout << q.back() << '\n';
        }
    }

    return 0;
}
