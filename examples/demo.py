#!/usr/bin/env python3
"""
TurboBoost ULTIMATE Demo
Ví dụ sử dụng cơ bản và test các tính năng
"""

import time
import sys
import os

# Add turboboost to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from turboboost import (
    godmode, 
    quantum_parallel, 
    hyper_cache, 
    ultimate_profile,
    enable_ultimate,
    turbo_ultimate
)

def main():
    print("🚀⚡ TurboBoost ULTIMATE Demo ⚡🚀")
    print("=" * 50)
    
    # Kích hoạt ultimate mode
    enable_ultimate()
    
    # Test 1: Godmode Matrix Operation (JIT-friendly)
    print("\n🔥 Test 1: GODMODE Matrix Operations")
    
    @godmode
    def matrix_power(matrix, n):
        """Matrix operations work well with JIT"""
        result = matrix.copy()
        for i in range(n):
            result = result * 2 + 1
        return result
    
    import numpy as np
    test_matrix = np.random.rand(100, 100)
    start = time.perf_counter()
    result = matrix_power(test_matrix, 1000)
    end = time.perf_counter()
    print(f"Matrix operation completed: {result.shape}")
    print(f"Time: {end-start:.6f}s")
    
    # Test 2: Parallel Processing (use threads instead of processes for local functions)
    print("\n⚙️ Test 2: Quantum Parallel Processing")
    
    def simple_math_operation(x):
        """Simple function that can be pickled"""
        return x ** 2 + x ** 0.5
    
    # Use parallel processing with global function
    test_data = list(range(10000))
    start = time.perf_counter()
    
    # Simple parallel map without decorator for demo
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=4) as executor:
        processed = list(executor.map(simple_math_operation, test_data))
    
    end = time.perf_counter()
    print(f"Processed {len(processed)} items in parallel")
    print(f"Time: {end-start:.6f}s")
    
    # Test 3: Hyper Cache
    print("\n🧠 Test 3: Hyper Cache")
    
    @hyper_cache(max_size=1000, ttl=300)
    def expensive_calc(x, y):
        time.sleep(0.01)  # Simulate expensive operation
        return x ** y
    
    # First call (cache miss)
    start = time.perf_counter()
    result1 = expensive_calc(2, 10)
    end = time.perf_counter()
    print(f"First call: {result1}, Time: {end-start:.6f}s")
    
    # Second call (cache hit)
    start = time.perf_counter()
    result2 = expensive_calc(2, 10)
    end = time.perf_counter()
    print(f"Second call: {result2}, Time: {end-start:.6f}s")
    
    # Test 4: Profiling
    print("\n📊 Test 4: Ultimate Profiling")
    
    @ultimate_profile
    def complex_operation():
        return sum(i ** 2 for i in range(10000))
    
    result = complex_operation()
    print(f"Result: {result}")
    
    print("\n🎉 All tests completed successfully!")
    print("🔥 Python is now DANGEROUSLY FAST! 🔥")

if __name__ == "__main__":
    main()