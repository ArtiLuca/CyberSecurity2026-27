#include <stdio.h>

bool isEven(int x) {
    return (x % 2 == 0);
}

int main() {

    int x;
    printf("Input positive integer: ");
    scanf("%d", &x);
    if (x <= 0) {
        printf("Invalid input. Quitting...");
        return 0;
    }

    if (isEven(x)) {
        printf("%d is even.\n", x);
    }
    else {
        printf("%d is odd.\n", x);
    }

    return 0;
}

