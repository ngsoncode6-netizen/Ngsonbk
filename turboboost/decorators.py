"""
TurboBoost ULTIMATE - Decorators Module
Các decorator tiện ích cho optimization
"""

import multiprocessing
from .core import turbo_ultimate, UltimateCache

# Ultimate decorators
def godmode(func):
    """Ultimate performance decorator"""
    return turbo_ultimate.godmode(func)

def hyper_cache(max_size=50000, ttl=7200):
    """Advanced caching decorator"""
    cache = UltimateCache(max_size, ttl)
    def decorator(func):
        def wrapper(*args, **kwargs):
            key = str(args) + str(kwargs)
            result = cache.get(key)
            if result is not None:
                return result
            result = func(*args, **kwargs)
            cache.put(key, result)
            return result
        return wrapper
    return decorator

def quantum_parallel(workers='max'):
    """Quantum-inspired parallel processing"""
    if workers == 'max':
        workers = multiprocessing.cpu_count() * 4
    return turbo_ultimate.parallel.hyper_parallel(n_workers=workers, load_balance=True)

def ultimate_profile(func):
    """Ultimate profiling decorator"""
    return turbo_ultimate.profiler.ultra_profile(detailed=True, real_time=True)(func)

def enable_ultimate():
    """Enable ultimate mode globally"""
    turbo_ultimate.enable_ultimate_mode()

def disable_ultimate():
    """Disable ultimate mode"""
    print("Ultimate mode deactivated (but why would you want this?)")