/* B3g, version A, part 2: this program has THREE memory bugs. Find them, and fix them.
 *
 * What it should do: print one label for each word, and the length of the longest label.
 * There's room for 11 letters on a label, so a longer word is cut to its first 11 letters.
 *
 *     ./a2_fix_labels laptop printer
 *     1. laptop
 *     2. printer
 *     longest: 7 letters
 *
 * It often looks right when you run it. Try more words, longer words, and the option that finds memory bugs:
 *     gcc -Wall -std=c11 -g -fsanitize=address a2_fix_labels.c -o a2_fix_labels && ./a2_fix_labels laptop printer
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    int count = argc - 1;
    if (count == 0) {
        printf("usage: ./a2_fix_labels WORD ...\n");
        return 1;
    }
    int *lengths = malloc(count * sizeof *lengths);
    if (lengths == NULL) {
        return 1;
    }

    char label[12];
    for (int i = 0; i < count; i++) {
        snprintf(label, sizeof label, "%s", argv[i + 1]);
        lengths[i] = (int)strlen(label);
        printf("%d. %s\n", i + 1, label);
    }

    int longest = 0;
    for (int i = 0; i < count; i++) {
        if (lengths[i] > longest) {
            longest = lengths[i];
        }
    }
    printf("longest: %d letters\n", longest);
    free(lengths);
    return 0;
}
