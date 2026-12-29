/* Demo for B3b: ask for memory, check, use it, give it back.
 * With the argument "leak" it "forgets" the last step. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    int n = 5;
    int *squares = malloc(n * sizeof *squares);     /* room for 5 ints: 20 bytes */
    if (squares == NULL) {
        return 1;                                   /* there was no memory left */
    }
    for (int i = 0; i < n; i++) {
        squares[i] = i * i;
    }
    for (int i = 0; i < n; i++) {
        printf("%d ", squares[i]);
    }
    printf("\n");

    if (argc > 1 && strcmp(argv[1], "leak") == 0) {
        squares = NULL;                             /* the address is lost, and nobody can free it now */
        return 0;
    }
    free(squares);
    return 0;
}
