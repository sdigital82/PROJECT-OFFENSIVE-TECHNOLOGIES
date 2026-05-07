#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void win() {
    printf("\n[+] Congratulations. You reached the hidden function!\n");
    printf("[+] Proof: FLAG{local_buffer_overflow_success}\n");
    exit(0);
}

void vuln() {
    char buffer[64];

    printf("Enter your input: ");
    gets(buffer);
    printf("You entered: %s\n", buffer);
}

int main() {
    setbuf(stdout, NULL);
    vuln();
    return 0;
}
