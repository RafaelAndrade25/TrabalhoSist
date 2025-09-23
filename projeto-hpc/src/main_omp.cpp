# include <omp.h>
# include <iostream>
# include <vector>
# include <cmath>
# include "utils.h"

int
main()
{
    const
int
N = 100000000;
double
sum = 0.0;

double
t0 = omp_get_wtime();

# pragma omp parallel for reduction(+:sum) schedule(dynamic, 1000)
for (int i = 0; i < N; i++)
{
    sum += std::sqrt(static_cast < double > (i));
}

double
t1 = omp_get_wtime();

std::cout << "OpenMP Result: sum = " << sum
     << ", time = " << t1 - t0 << "s"
     << ", threads = " << omp_get_max_threads() << std::endl;

return 0;
}