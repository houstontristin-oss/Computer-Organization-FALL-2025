/**
 * Determine the resolution of your timer in C
 *
 * CS / CMPE 2210
 * Computer Organization
 * Clayton Cafiero <cbcafier@uvm.edu>
 * 2025-09-07
 */
#include <time.h>
#include <stdio.h>


int main(void)
{

    /**
     * On *nix-y systems, macOS or Linux, this will most likely report
     * 1000000, indicating that resolution is in microseconds. On Windows,
     * it's likely that this reports 1000, indicating resolution in thousandths
     * of a second. IMPORTANT: This is NOT the frequency of your CPU clock.
     * It's only the resolution of the program timer provided by time.h.
     */
    printf("Clocks per second: %lu\n", CLOCKS_PER_SEC);

}
