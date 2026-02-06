import time

def solve_vdw_fixed_point():
    # Given Constants [cite: 11]
    R = 0.08206
    Tc = 407.5
    Pc = 111.3
    T = 250 + 273.15 # 523.15 K [cite: 6]
    P = 10           # [cite: 6]
    
    # VdW Constants [cite: 9, 10]
    a = (27 * R**2 * Tc**2) / (64 * Pc)
    b = (R * Tc) / (8 * Pc)
    
    # Fixed-point function g(v) for VdW [cite: 13]
    # Rearranged from (P + a/v^2)(v - b) = RT
    def g(v):
        return (R * T) / (P + (a / v**2)) + b

    # Initial Guess (Ideal Gas)
    v = (R * T) / P
    tol = 1e-6
    max_iter = 100
    
    # Metrics
    iteration_count = 0
    start_time = time.perf_counter()

    print(f"{'Iter':<6} | {'Volume (v)':<12} | {'Error':<12}")
    print("-" * 35)

    for i in range(1, max_iter + 1):
        iteration_count = i
        v_new = g(v)
        error = abs(v_new - v)
        
        print(f"{i:<6} | {v_new:<12.6f} | {error:<12.2e}")
        
        if error < tol:
            v = v_new
            break
        v = v_new

    end_time = time.perf_counter()
    
    print("-" * 35)
    print(f"Final VdW Molar Volume: {v:.5f} L/mol")
    print(f"Total Iterations: {iteration_count}")
    print(f"Execution Time: {end_time - start_time:.8f} seconds")

if __name__ == "__main__":
    solve_vdw_fixed_point()