Compilation command for the vuln.c code
gcc -g -fno-stack-protector -no-pie -z execstack -o vuln vuln.c
