#include <iostream>
#include <deque>
#include <string>

int main() {
    int N;
    std::cin >> N;

    std::deque<int> dq;
    std::string cmd;

    // push_front X : 정수 X를 앞에 삽입
    // push_back X : 정수 X를 뒤에 삽입
    // pop_front : 앞에서 제거하고 출력. 비었으면 -1
    // pop_back : 뒤에서 제거하고 출력. 비었으면 -1
    // size : 덱 크기 출력
    // empty : 비어있으면 1, 아니면 0
    // front : 맨 앞 출력. 비었으면 -1
    // back : 맨 뒤 출력. 비었으면 -1
    while (N--) {
        std::cin >> cmd;

        if (cmd == "push_front") {
            int x;
            std::cin >> x;
            dq.push_front(x); // 앞에 x 삽입
        }
        else if (cmd == "push_back") {
            int x;
            std::cin >> x;
            dq.push_back(x); // 뒤에 x 삽입
        }
        else if (cmd == "pop_front") {
            if (dq.empty()) std::cout << -1 << '\n';
            else {
                std::cout << dq.front() << '\n';
                dq.pop_front(); // 앞에서 제거
            }
        }
        else if (cmd == "pop_back") {
            if (dq.empty()) std::cout << -1 << '\n';
            else {
                std::cout << dq.back() << '\n';
                dq.pop_back(); // 뒤에서 제거
            }
        }
        else if (cmd == "size") {
            std::cout << dq.size() << '\n'; // 덱 크기 출력
        }
        else if (cmd == "empty") {
            std::cout << (dq.empty() ? 1 : 0) << '\n'; // 비었는지 확인
        }
        else if (cmd == "front") {
            if (dq.empty()) std::cout << -1 << '\n';
            else std::cout << dq.front() << '\n'; // 맨 앞 값 출력
        }
        else if (cmd == "back") {
            if (dq.empty()) std::cout << -1 << '\n';
            else std::cout << dq.back() << '\n'; // 맨 뒤 값 출력
        }
    }

    return 0;
}
