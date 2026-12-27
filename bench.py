import ctypes
import time
lib = ctypes.CDLL("./libkernel_r7.so")
ptr = ctypes.POINTER(ctypes.c_int64)
lib.step_1d.argtypes = [ptr, ctypes.c_int, ctypes.c_int]
lib.step_1d.restype = ctypes.c_int64
lib.step_2d.argtypes = [ptr, ctypes.c_int, ctypes.c_int]
lib.step_2d.restype = ctypes.c_int64
start = 1_000_000
grid_1d = (ctypes.c_int64 * 33)(start)
t0 = time.perf_counter()
total_1d = lib.step_1d(grid_1d, 33, 2_000_000)
t1 = time.perf_counter()
print(f"1D: {(t1 - t0) * 1000:.2f} ms | drift={total_1d - start}")
grid_2d = (ctypes.c_int64 * 289)(start)
t2 = time.perf_counter()
total_2d = lib.step_2d(grid_2d, 17, 100_000)
t3 = time.perf_counter()
print(f"2D: {(t3 - t2) * 1000:.2f} ms | drift={total_2d - start}")
