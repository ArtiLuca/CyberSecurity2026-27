#include <stdio.h>

int main() {
    printf("Starting calculation...\n");
    int x = 12;
    int y = x - 4;
    int z = y * 2 + 3;
    if (z % 2 == 0) {
        printf("Final value: %d\n", z);
    }
    else {
        printf("%d is not even. Try again.\n", z);
    }
    return 0;
}