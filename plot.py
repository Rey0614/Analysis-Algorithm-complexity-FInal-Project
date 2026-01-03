import matplotlib.pyplot as plt
import time
import sys
import argparse

sys.setrecursionlimit(10000)

def gcd_iterative(a, b):
    while b != 0:
        a, b = b, a % b
    return a
  
def gcd_recursive(a, b):
    if b == 0:
        return a
    return gcd_recursive(b, a % b)

if __name__ == "__main__":
    
    parser = argparse.ArgumentParser(description="Visualize algorithm complexity for GCD")
    parser.add_argument("--input", type=int, default=10000, help="Maximum range value for n")
    args = parser.parse_args()
    
    
    fixed_number = 100000
    
    
    input_range = range(1, args.input + 1, 20)
    
    
    iterative_times = []
    recursive_times = []

    print(f"Starting with fixed number = {fixed_number} and variable n from 1 to {args.input}")
    
    for n in input_range:
       
        start_time = time.perf_counter()
        gcd_iterative(fixed_number, n)
        end_time = time.perf_counter()
        iterative_times.append(end_time - start_time)
        
        start_time = time.perf_counter()
        gcd_recursive(fixed_number, n)
        end_time = time.perf_counter()
        recursive_times.append(end_time - start_time)

    
    print("Finished. Creating plot...")
    
    plt.figure(figsize=(12, 7))
    
    
    plt.plot(input_range, iterative_times, label="Iterative - O(log n)")
    plt.plot(input_range, recursive_times, label="Recursive - O(log n)")
    
    plt.xlabel("Input Size 'n'")
    plt.ylabel("Execution Time (seconds)")
    plt.title(f"Algorithm Complexity Comparison: Calculating gcd({fixed_number}, n)")
    plt.legend()
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)

    plt.show()