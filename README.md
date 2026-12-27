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
2. Compile the C kernel for your CPU:gcc -O2 -march=native -shared -fPIC kernel_r7.c -o libkernel_r7.so
3. Run the benchmark:python3 bench.py
4. Optional – check the math proof (requires Lean 4; no output means every proof passed):
bash
lean ConservationProof.lean
Verwende Code mit Vorsicht.
