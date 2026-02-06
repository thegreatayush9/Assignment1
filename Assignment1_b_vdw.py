import time

def solve_vdw_bisection():
    # Constants [cite: 11]
    R = 0.08206
    Tc, Pc = 407.5, 111.3
    T, P = 250 + 273.15, 10
    
    # VdW Constants [cite: 9, 10]
    a = (27 * R**2 * Tc**2) / (64 * Pc)
    b = (R * Tc) / (8 * Pc)

    # f(v) = 0 for VdW
    def f(v):
        return (P + a/v**2)*(v - b) - R*T

    # Initial Interval 
    v_low = b + 0.01 
    v_high = 10.0
    tol = 1e-6
    
    iteration_count = 0
    start_time = time.perf_counter()

    print(f"Iter   | Volume (v)   | Error")
    print("-" * 35)

    while (v_high - v_low) / 2 > tol:
        iteration_count += 1
        v_mid = (v_low + v_high) / 2
        error = (v_high - v_low) / 2
        
        print(f"{iteration_count:<6} | {v_mid:<12.6f} | {error:<12.2e}")
        
        if f(v_mid) == 0:
            break
        elif f(v_low) * f(v_mid) < 0:
            v_high = v_mid
        else:
            v_low = v_mid

    end_time = time.perf_counter()
    
    print("-" * 35)
    print(f"Final VdW Molar Volume: {v_mid:.5f} L/mol")
    print(f"Total Iterations: {iteration_count}")
    print(f"Execution Time: {end_time - start_time:.8f} seconds")

solve_vdw_bisection()