#include <stdio.h>

int compute(int x, int y) {
    int z = (x + y) * 2;
    return z;
}

int main() {
    int res = compute(7, 3);
    printf("Answer: %d\n", res);
    return 0;
}