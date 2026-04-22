#include <iostream>   // 입출력 사용
#include <stack>      // STL stack 사용

int main() {
    std::ios::sync_with_stdio(false); // 입출력 속도 향상
    std::cin.tie(nullptr);

    int K;              // 입력 개수
    std::cin >> K;

    std::stack<int> s;  // 정수를 저장할 스택 선언

    for (int i = 0; i < K; ++i) {
        int num;
        std::cin >> num;

        if (num == 0) {
            // 0이면 가장 최근의 수를 제거
            if (!s.empty()) s.pop();
        } else {
            // 0이 아니면 스택에 추가
            s.push(num);
        }
    }

    // 스택에 남아있는 모든 수를 합산
    int sum = 0;
    while (!s.empty()) {
        sum += s.top(); // 스택의 top 값을 더하고
        s.pop();        // 제거
    }

    std::cout << sum << '\n'; // 최종 합 출력

    return 0;
}
