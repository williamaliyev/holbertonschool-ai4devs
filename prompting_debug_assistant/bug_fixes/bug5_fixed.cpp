#include <iostream>

// Return the percentage of students who passed.
double passRate(int passed, int total) {
    if (total == 0) {
        return 0.0;
    }
    double rate = 100.0 * passed / total;
    return rate;
}

int main() {
    std::cout << passRate(3, 4) << std::endl;  // expected: 75
    std::cout << passRate(5, 5) << std::endl;  // expected: 100
    return 0;
}
