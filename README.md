Integer-Exact Packed Solver Benchmark - Round 7 (v0.7)

This benchmark spreads heat using only whole numbers (int64_t) instead of decimals (Float64). Nothing gets rounded away, so the total sum stays exact (0 drift).

Measured Results (Single CPU Core)

| Benchmark Case | Float64 (Python) | Round 7 Native &#8209;O3 | Speedup vs. Round6 | Speedup vs. Float64 | Int64 Drift |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **1D Thermal Pipe** (2M steps) | 7,061.0 ms | **15.8 ms** | **1.4x** | **448x** | **0 (exact)** |
| **2D Chip Heat Grid** (100k steps) | 9,410.0 ms | **8.6 ms** | **2.2x** | **1068x** | **0 (exact)** |

What Changed in Round 7

1. Red-Black Sweeps: Neighbors are updated in two separate passes (even, then odd), so the compiler can process multiple cells at once.
2. Formal Proof in Lean 4 (0 sorry): Confirms exact sum conservation (center_exchange_conserves_sum, interior_exchange_conserves_sum) and lossless 64-bit state packing (pack64_roundtrip).

How to Run It Yourself

Open a terminal (Linux, macOS, or WSL/Ubuntu on Windows). Make sure git, gcc, and python3 are installed.
1. Download the project and open the folder:
bash
git clone https://github.com/joesen88/uniquant-int-solver-bench-r7.git
cd uniquant-int-solver-bench-r7
2. Compile the C kernel for your CPU:gcc -O3 -march=native -shared -fPIC kernel_r7.c -o libkernel_r7.so
3. Run the benchmark:python3 bench.py
4. Optional – check the math proof (requires Lean 4; no output means every proof passed):
bash
lean ConservationProof.lean
Verwende Code mit Vorsicht.
Reuse This for Your Own Research

This solver updates a conserved quantity between neighboring cells on a grid. Because it uses signed 64-bit integers (int64_t) instead of floating-point numbers (Float64), every unit subtracted from one cell is added to its neighbor with zero rounding drift (drift = 0).

Real Research Use Cases

• Porous-media and soil tracer transport (1D / 2D): Hydrology and geochemistry groups track how dissolved solutes, salts, or isotopes spread through sediment cores (1D columns) or thin porous layers (2D slices) over long time horizons. Expressing mass in fixed integer quanta (such as picograms or moles scaled by a fixed factor) enforces exact mass balance across millions of steps.
• Solid-state diffusion and defect migration (1D / 2D): Materials-science models simulate how vacancies, dopants, or interstitial atoms hop between adjacent lattice sites during annealing. Because atom counts are discrete by nature, integer pairwise exchange avoids fractional drift while keeping long-time trajectories bit-reproducible across machines.
• Thermal conduction in micro- and nanoscale devices (1D / 2D): Heat-transport studies on thin films, nanowires, or chip cross-sections solve discrete energy balance between adjacent control volumes. Scaling thermal energy into integer quanta guarantees exact energy conservation in closed systems without floating-point accumulation error.

What You Need to Change to Use It

1. Choose a fixed quantum: Scale physical values into integers before loading them (for example, store 1.5 nanomoles as 1_500_000 femtomoles in int64_t).
2. Load your initial profile: Populate the input array with the measured or modeled starting state across all cells instead of placing 1_000_000 only in cell 0 as in bench.py.
3. Adapt the exchange operator and boundaries: Modify the pairwise exchange in kernel_r7.c to match your diffusivity and time-step ratio (keeping it within the stability limit), and set flux to 0 at impermeable boundaries or masked regions.
4. Update grid dimensions and check range: Replace the fixed demo sizes (33 in 1D, 17 x 17 in 2D) to match your domain, and verify that cell values and the weighted total stay safely inside signed int64_t limits.
5. Rebuild and re-verify: Compile with gcc -O3 -march=native -shared -fPIC kernel_r7.c -o libkernel_r7.so, update ConservationProof.lean if you alter the pairwise exchange rule, and confirm that the weighted sum at the end matches the initial total (drift = 0).
