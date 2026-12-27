# Integer-Exact Packed Solver Benchmark - Round 7 (v0.7)

Seventh milestone: decoupled Red-Black sweeps in C and Lean 4 (0 drift, 0 sorry).

## Measured Results (Single CPU Core)

| Case | Float64 | Round 7 | vs R6 | vs Float64 | Drift |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1D (2M) | 7,061.0 ms | 15.75 ms | 1.41x | 448.4x | 0 |
| 2D (100k) | 9,410.0 ms | 12.15 ms | 1.63x | 774.5x | 0 |

## What Changed

1. Red-Black Sweeps: Even/odd passes remove loop dependencies for SIMD vectorization.
2. Lean 4 Proofs: Verified sum conservation and 64-bit state packing with zero drift.

## Quick Start

- Build: gcc -O2 -march=native -shared -fPIC kernel_r7.c -o libkernel_r7.so
- Verify: lean ConservationProof.lean
