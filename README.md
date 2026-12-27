Integer-Exact Packed Solver Benchmark - Round 7 (v0.7)

This benchmark spreads heat using only whole numbers (int64_t) instead of decimals (Float64). Nothing gets rounded away, so the total sum stays exact (0 drift).

Measured Results (Single CPU Core)

| Benchmark Case | Float64 (Python) | Round 7 Native (`-O1`) | Speedup vs. Round 6 | Speedup vs. Float64 | Int64 Drift |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **1D Thermal Pipe** (2M steps) | 7,061.0 ms | **15.75 ms** | **1.41x** | **448.4x** | **0 (exact)** |
| **2D Chip Heat Grid** (100k steps) | 9,410.0 ms | **12.15 ms** | **1.63x** | **774.5x** | **0 (exact)** |

What Changed in Round 7

1. Red-Black Sweeps: Neighbors are updated in two separate passes (even, then odd), so the compiler can process multiple cells at once.
2. Formal Proof in Lean 4 (0 sorry): Confirms exact sum conservation (center_exchange_conserves_sum, interior_exchange_conserves_sum) and lossless 64-bit state packing (pack64_roundtrip).

How to Run It Yourself

Open a terminal (Linux, macOS, or WSL/Ubuntu on Windows). Make sure git, gcc, and python3 are installed.
1. Download the project and open the folder:
bash
git clone https://github.com/joesen88/uniquant-int-solver-bench-r7.git
cd uniquant-int-solver-bench-r7
Verwende Code mit Vorsicht.
2. Build the C library for your own CPU:
bash
gcc -O2 -march=native -shared -fPIC kernel_r7.c -o libkernel_r7.so
Verwende Code mit Vorsicht.
3. Run a quick test with Python (starts with 1000000 in the first cell and checks that the weighted total stays 1000000):
bash
python3 -c "import ctypes, time; lib = ctypes.CDLL('./libkernel_r7.so'); p = ctypes.POINTER(ctypes.c_int64); lib.step_1d.argtypes = lib.step_2d.argtypes = [p, ctypes.c_int, ctypes.c_int]; lib.step_1d.restype = lib.step_2d.restype = ctypes.c_int64; a1 = (ctypes.c_int64 * 33)(1000000); t0 = time.perf_counter(); s1 = lib.step_1d(a1, 33, 2000000); t1 = time.perf_counter(); a2 = (ctypes.c_int64 * 289)(1000000); t2 = time.perf_counter(); s2 = lib.step_2d(a2, 17, 100000); t3 = time.perf_counter(); print(f'1D: {(t1-t0)*1000:.2f} ms, drift={s1-1000000}'); print(f'2D: {(t3-t2)*1000:.2f} ms, drift={s2-1000000}')"
Verwende Code mit Vorsicht.
Both lines print your CPU's runtime in milliseconds and end with drift=0.
4. Optional – check the math proof (requires Lean 4; no output means every proof passed):
bash
lean ConservationProof.lean
Verwende Code mit Vorsicht.
