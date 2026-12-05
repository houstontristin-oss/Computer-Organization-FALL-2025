3/**
 * A minimal loop in C
 * Can't get much simpler than this. This loop has no body!
 *
 * CS / CMPE 2210
 * Computer Organization
 * Clayton Cafiero <cbcafier@uvm.edu>
 * 2025-09-09
 */
int main(void)
{

    for (unsigned int i = 65535; i > 0; --i);
    // Why did I choose 65,535?

    return 0;
}