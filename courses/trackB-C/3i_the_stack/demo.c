/* Demo for B3i: three frames, each with its own local variable. */
#include <stdio.h>

void helper(void) {
    int depth = 3;
    printf("helper: my frame is on top now, depth = %d\n", depth);
}

void greet(const char *who) {
    int depth = 2;
    printf("greet: hello %s, depth = %d\n", who, depth);
    helper();
    printf("greet: helper returned, depth = %d\n", depth);
}

int main(void) {
    int depth = 1;
    printf("main: starting, depth = %d\n", depth);
    greet("Milo");
    printf("main: all done, depth = %d\n", depth);
    return 0;
}
