#include <stdio.h>

unsigned long long powerIterative(int x) {
    unsigned long long result = 1;
    
    for (int i = 0; i < x; i++) {
        result *= 2;
    }
    
    return result;
}

int main() {
    int x = 5;
    printf("Iterative 2^%d = %llu\n", x, powerIterative(x));
    return 0;
}