/* Demo for B3d: qsort sorts anything, if you tell it how to compare two things. Here: the letters of a word. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int by_letter(const void *a, const void *b) {
    char x = *(const char *)a;
    char y = *(const char *)b;
    if (x < y) return -1;
    if (x > y) return 1;
    return 0;
}

int by_letter_backwards(const void *a, const void *b) {
    return by_letter(b, a);
}

int main(void) {
    char word[] = "firewall";

    qsort(word, strlen(word), sizeof word[0], by_letter);
    printf("%s\n", word);
    qsort(word, strlen(word), sizeof word[0], by_letter_backwards);
    printf("%s\n", word);
    return 0;
}
