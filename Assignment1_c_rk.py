import time
import math

def solve_rk_newton():
    # Constants
    R = 0.08206
    Tc, Pc = 407.5, 111.3
    T, P = 250 + 273.15, 10
    
    a = (0.42748 * R**2 * Tc**2.5) / Pc
    b = (0.08664 * R * Tc) / Pc

    # f(v) and f'(v) for RK
    f = lambda v: P - (R*T)/(v - b) + a/(math.sqrt(T) * v * (v + b))
    df = lambda v: (R*T)/(v-b)**2 - (a*(2*v + b)) / (math.sqrt(T) * (v**2 + v*b)**2)

    v = R * T / P
    tol = 1e-6
    
    iteration_count = 0
    start_time = time.perf_counter()

    print(f"Iter   | Volume (v)   | Error")
    print("-" * 35)

    for i in range(1, 100):
        iteration_count = i
        v_new = v - f(v)/df(v)
        error = abs(v_new - v)
        
        print(f"{i:<6} | {v_new:<12.6f} | {error:<12.2e}")
        
        if error < tol:
            v = v_new
            break
        v = v_new

    end_time = time.perf_counter()
    
    print("-" * 35)
    print(f"Final RK Molar Volume: {v:.5f} L/mol")
    print(f"Total Iterations: {iteration_count}")
    print(f"Execution Time: {end_time - start_time:.8f} seconds")

solve_rk_newton()