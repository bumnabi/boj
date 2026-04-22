#include <iostream>
#include <stack>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int N;
    std::cin >> N;

    std::vector<int> sequence(N);      // 입력으로 주어지는 수열
    for (int i = 0; i < N; ++i) {
        std::cin >> sequence[i];
    }

    std::stack<int> st;                // 수열 생성을 위한 스택
    std::vector<char> result;          // 연산 결과 저장
    int current = 1;                   // 1부터 N까지 push할 숫자

    for (int i = 0; i < N; ++i) {
        int target = sequence[i];

        // target 숫자까지 스택에 push
        while (current <= target) {
            st.push(current);
            result.push_back('+');
            ++current;
        }

        // top이 target과 다르면 불가능한 수열
        if (st.top() != target) {
            std::cout << "NO\n";
            return 0;
        }

        // top이 target과 같으면 pop
        st.pop();
        result.push_back('-');
    }

    // 결과 출력
    for (char op : result) {
        std::cout << op << '\n';
    }

    return 0;
}
