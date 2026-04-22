#include <iostream>
#include <stack>
#include <string>

int main() {
    int T;
    std::cin >> T; // 테스트 케이스 수

    while (T--) {
        std::string s;
        std::cin >> s;

        std::stack<char> st;
        bool isValid = true; // 올바른 괄호 문자열인지 확인하는 변수

        for (char c : s) {
            if (c == '(') {
                st.push(c); // 여는 괄호면 스택에 넣음
            }
            else if (c == ')') {
                if (st.empty()) {
                    isValid = false; // 짝이 맞지 않음
                    break;
                }
                st.pop(); // 짝이 맞는 여는 괄호 제거
            }
        }

        // 모든 괄호가 짝을 이루었는지 확인
        if (!st.empty()) isValid = false;

        std::cout << (isValid ? "YES" : "NO") << '\n';
    }

    return 0;
}
