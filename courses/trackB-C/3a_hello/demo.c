/* Demo for B3a: one placeholder for each kind of value. */
#include <stdio.h>

int main(void) {
    int port = 443;
    double load = 0.8372;
    char drive = 'C';
    const char *host = "web-01";

    printf("%s listens on port %d\n", host, port);
    printf("[%d] [%6d] [%06d]\n", port, port, port);
    printf("load: %.1f, or more exactly %.3f\n", load, load);
    printf("drive %c has the number %d\n", drive, drive);
    printf("port %d is %x in hex\n", port, port);
    return 0;
}
