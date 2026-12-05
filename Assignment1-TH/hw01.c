/* 

Write a C program that prints the size in bytes and range of values of the following types:
char,
short,
int,
unsigned int,
long,
unsigned long,
float, and
double.

*/



/**
 * CS / CMPE 2210 Computer Organization
 * Tristin Houston
 */
#include <float.h>
#include <stdio.h>
#include <limits.h>

int main(void)
{
    printf("Size of char is %zu byte(s).\n", sizeof(char));
    printf("The range of values for char is [%d, %d].\n", CHAR_MIN, CHAR_MAX);
    
   printf("Size of short: %zu byte(s)\n", sizeof(short));
    printf("Range of short: [%d, %d]\n\n", SHRT_MIN, SHRT_MAX);

    printf("Size of int: %zu byte(s)\n", sizeof(int));
    printf("Range of int: [%d, %d]\n\n", INT_MIN, INT_MAX);

    printf("Size of unsigned int: %zu byte(s)\n", sizeof(unsigned int));
    printf("Range of unsigned int: [0, %u]\n\n", UINT_MAX);

    printf("Size of long: %zu byte(s)\n", sizeof(long));
    printf("Range of long: [%ld, %ld]\n\n", LONG_MIN, LONG_MAX);

    printf("Size of unsigned long: %zu byte(s)\n", sizeof(unsigned long));
    printf("Range of unsigned long: [0, %lu]\n\n", ULONG_MAX);

    printf("Size of float: %zu byte(s)\n", sizeof(float));
    printf("Range of float: [%E, %E]\n\n", -FLT_MAX, FLT_MAX);
    printf("Smallest positive normalized float: %E\n\n", FLT_MIN);


    printf("Size of double: %zu byte(s)\n", sizeof(double));
    printf("Range of double: [%E, %E]\n\n", -DBL_MAX, DBL_MAX);
    printf("Smallest positive normalized double: %E\n\n", DBL_MIN);

    return 0;
}






