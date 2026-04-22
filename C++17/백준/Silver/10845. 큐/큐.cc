#include <iostream>
#include <queue>
#include <string>

// ** 정수를 저장하는 큐를 구현 **
// 명령의 종류:
//     push X: 정수 X를 큐에 넣는다.
//     pop: 큐에서 가장 앞에 있는 정수를 빼고 출력. 없으면 -1.
//     size: 큐에 들어있는 정수의 개수를 출력.
//     empty: 큐가 비어있으면 1, 아니면 0 출력.
//     front: 큐의 가장 앞에 있는 정수 출력. 없으면 -1.
//     back: 큐의 가장 뒤에 있는 정수 출력. 없으면 -1.

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr); // 입출력 최적화

    int N;
    std::cin >> N;

    std::queue<int> q; // C++ STL의 큐 사용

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
                std::cout << q.front() << '\n'; // 앞의 원소 출력
                q.pop(); // 제거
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
