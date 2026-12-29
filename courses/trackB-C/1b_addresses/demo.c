/* Demo for B1b: a copy, an address, and an array. */
#include <stdio.h>

void add_to_copy(int x) {
    x = x + 1;
    printf("  inside: %d\n", x);
}

void add_to_original(int *x) {
    *x = *x + 1;
    printf("  inside: %d\n", *x);
}

int main(void) {
    int door = 7;

    add_to_copy(door);
    printf("door is %d\n", door);
    add_to_original(&door);
    printf("door is %d\n", door);

    int codes[3] = {10, 20, 30};
    for (int i = 0; i < 3; i++) {
        printf("codes[%d] is %d, at %p\n", i, codes[i], (void *)&codes[i]);
    }
    printf("*(codes + 1) is %d\n", *(codes + 1));
    return 0;
}
