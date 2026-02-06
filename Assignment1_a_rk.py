import time
import math

def solve_rk_fixed_point():
    # Given Constants [cite: 11]
    R = 0.08206
    Tc = 407.5
    Pc = 111.3
    T = 250 + 273.15 # 523.15 K
    P = 10
    
    # RK Constants (Standard empirical values)
    a = (0.42748 * R**2 * Tc**2.5) / Pc
    b = (0.08664 * R * Tc) / Pc
    
    # Fixed-point function g(v) for RK
    def g(v):
        term_attractive = a / (math.sqrt(T) * v * (v + b))
        return (R * T) / (P + term_attractive) + b

    # Initial Guess (Ideal Gas)
    v = (R * T) / P
    tol = 1e-6
    max_iter = 100
    
    # Metrics 
    iteration_count = 0
    start_time = time.perf_counter()

    print(f"{'Iter':<5} | {'Volume (v)':<12} | {'Error':<12}")
    print("-" * 35)

    for i in range(1, max_iter + 1):
        iteration_count = i
        v_new = g(v)
        error = abs(v_new - v)
        
        print(f"{i:<5} | {v_new:<12.6f} | {error:<12.2e}")
        
        if error < tol:
            break
        v = v_new

    end_time = time.perf_counter()
    
    print("-" * 35)
    print(f"Final RK Molar Volume: {v_new:.5f} L/mol")
    print(f"Total Iterations: {iteration_count}")
    print(f"Execution Time: {end_time - start_time:.8f} seconds")

solve_rk_fixed_point()