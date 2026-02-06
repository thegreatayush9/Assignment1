import time

def solve_vdw_newton():
    # Constants
    R = 0.08206
    Tc, Pc = 407.5, 111.3
    T, P = 250 + 273.15, 10
    
    a = (27 * R**2 * Tc**2) / (64 * Pc)
    b = (R * Tc) / (8 * Pc)

    # Function and its Derivative
    f = lambda v: (P + a/v**2)*(v - b) - R*T
    df = lambda v: P - a/v**2 + (2*a*b)/v**3

    # Initial Guess (Ideal Gas)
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
    print(f"Final VdW Molar Volume: {v:.5f} L/mol")
    print(f"Total Iterations: {iteration_count}")
    print(f"Execution Time: {end_time - start_time:.8f} seconds")

solve_vdw_newton()