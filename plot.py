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
    parser = argparse.ArgumentParser(description="Visualize algorithm complexity for exponentiation")
    parser.add_argument("--input", type=int, default=10000, help="Maximum range value for n (the exponent)")
    args = parser.parse_args()
    
    angka = 100000
    
    semua_n = range(1, args.input + 1, 20)
    
    itarative_time = []
    recursive_time = []

    print(f"Starting with this number of angka = {angka} and with variable n starting from 1 to 100000")
    
    for n in semua_n:
        waktu_mulai = time.perf_counter()
        gcd_iterative(angka, n)
        waktu_selesai = time.perf_counter()
        itarative_time.append(waktu_selesai - waktu_mulai)
        
        waktu_mulai = time.perf_counter()
        gcd_recursive(angka, n)
        waktu_selesai = time.perf_counter()
        recursive_time.append(waktu_selesai - waktu_mulai)

    print("終了。プロットを作っています。。。")
    
    plt.figure(figsize=(12, 7))
    
    plt.plot(semua_n, itarative_time, label="Iterative - O(n)")
    plt.plot(semua_n, recursive_time, label="Recursive - O(n)")
    
    plt.xlabel("Input Size 'n' (greatest common divisor)")
    plt.ylabel("Execution Time (seconds)")
    plt.title(f"Algorithm Complexity Comparison: Calculating gcd({angka}, n)")
    plt.legend()
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)


    plt.show()