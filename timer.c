#include <stdio.h>
#include <time.h>

/*
 *
 * Task 1: Determine nominal clock rate for calculations Run the Python program provided on
    Brightspace and record your CPU clock frequency here (should be in GHz).
        CPU frequency:
        Current: 3.50 GHz
        Minimum: 0.60 GHz
        Maximum: 3.50 GHz
    Task 2: Determine the resolution of your C timer Compile and run the C code provided on
    Brightspace and record your clocks per second here.
    N.B.: This not your clock speed. This is your timer resolution.
        Clocks per second: 1000000

    Task 3: Generate assembly code for a simple loop
    Modify the starter code provided on Brightspace, and compile as indicated to produce assembly code.
    Inspect the assembly code and identify the loop.
    I generated assembly code and found the loop.
    --> Y <--     N (circle one)
    LBB0_1:      ; =>This Inner Loop Header: Depth=1

    Task 4: Count the number of instructions in your loop How many instructions are in your loop?
    Make sure you include instructions in the loop header (loop control) and the body of the loop.
    Enter the number of instructions here: 6 instructions

    Task 5: Set a timer in C and record CPU time used See example posted on Brightspace. Save your
    file as my_timer.c. Compile and run.
    How much time did your loop consume?
    CPU time used: 0.000002 seconds

        CPI, or cycles per instruction, is an empirical measure
        of the average number of cycles required to perform a task or tasks. In order to compute this we need the
        information you’ve gathered in the previous tasks.

        a)  Take the time it took for your loop to execute (CPU time) and multiply by your clock rate. This the number of
        total clock cycles.
            CPU time used: 0.000002 seconds
            0.000002 * 3,500,000,000 = 7000

        b)  Take the number of instructions per loop and multiply by the number of times the loop executes. This is your
        total instruction count.
            6 * 362 = 2172
            n = 362


        c)  Divide total clock cycles by total instruction count. The result is the approximate CPI. Enter your CPI calculation
        here:
            7000/2172 = 3.22

        Task 7: Thoughts about this experiment
        1. Do you think your measurement is accurate? Why or why not?
            Not entirely accurate-- Due to the loops small size (n=362) there is also a very small window of runtime

        2. How might you alter this experiment to get a more accurate result?
            Increase the number of loop iterations or run the loop multiple times and average.
 */


int main(void)
{
    clock_t start, end;
    double cpu_time_used;

    unsigned int n = 362;
    volatile unsigned int sum = 0;   // volatile: don’t optimize away
    unsigned int i;

    start = clock();   // record starting CPU time

    for (i = 0; i < n; i++) {
        sum += i;
    }

    end = clock();     // record ending CPU time

    cpu_time_used = ((double)(end - start)) / CLOCKS_PER_SEC;

    printf("CPU time used: %f seconds\n", cpu_time_used);

    return 0;
}
