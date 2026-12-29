"""Exact test gcd(k^n - 1, l^n - 1) == 1 through GMP (ctypes), with a pure-Python fallback.

Only exact integer arithmetic is used. The GMP path and the Python path give the same answer;
the self-test at the bottom compares them.
"""
import ctypes
import ctypes.util
import math
import os

_LIB = None


def _load():
    global _LIB
    if _LIB is not None:
        return _LIB
    candidates = [os.environ.get("GMP_LIB", ""), "/opt/homebrew/lib/libgmp.dylib",
                  "/usr/local/lib/libgmp.dylib", ctypes.util.find_library("gmp") or ""]
    for path in candidates:
        if path and os.path.exists(path) or (path and not path.startswith("/")):
            try:
                _LIB = ctypes.CDLL(path)
                return _LIB
            except OSError:
                pass
    _LIB = False
    return _LIB


class _Mpz(ctypes.Structure):
    _fields_ = [("alloc", ctypes.c_int), ("size", ctypes.c_int), ("d", ctypes.c_void_p)]


def gcd_is_one_gmp(n: int, k: int, l: int) -> bool:
    lib = _load()
    if not lib:
        raise RuntimeError("GMP not available")
    a, b = _Mpz(), _Mpz()
    lib.__gmpz_init(ctypes.byref(a))
    lib.__gmpz_init(ctypes.byref(b))
    try:
        lib.__gmpz_set_str(ctypes.byref(a), str(k).encode(), 10)
        lib.__gmpz_set_str(ctypes.byref(b), str(l).encode(), 10)
        lib.__gmpz_pow_ui(ctypes.byref(a), ctypes.byref(a), ctypes.c_ulong(n))
        lib.__gmpz_pow_ui(ctypes.byref(b), ctypes.byref(b), ctypes.c_ulong(n))
        lib.__gmpz_sub_ui(ctypes.byref(a), ctypes.byref(a), ctypes.c_ulong(1))
        lib.__gmpz_sub_ui(ctypes.byref(b), ctypes.byref(b), ctypes.c_ulong(1))
        lib.__gmpz_gcd(ctypes.byref(a), ctypes.byref(a), ctypes.byref(b))
        return lib.__gmpz_cmp_ui(ctypes.byref(a), ctypes.c_ulong(1)) == 0
    finally:
        lib.__gmpz_clear(ctypes.byref(a))
        lib.__gmpz_clear(ctypes.byref(b))


def gcd_value_py(n: int, k: int, l: int) -> int:
    return math.gcd(k ** n - 1, l ** n - 1)


def gcd_is_one(n: int, k: int, l: int) -> bool:
    lib = _load()
    if lib:
        return gcd_is_one_gmp(n, k, l)
    return gcd_value_py(n, k, l) == 1


if __name__ == "__main__":
    import random
    import time
    rng = random.Random(1)
    for _ in range(300):
        n = rng.randint(1, 400)
        k = rng.randint(2, 60)
        l = rng.randint(k + 1, 80)
        assert gcd_is_one_gmp(n, k, l) == (gcd_value_py(n, k, l) == 1), (n, k, l)
    for n, k, l in [(30000, 10 ** 10, 10 ** 11 + 3), (20160, 823479392318934521221681352176386933,
                                                   823482848337929219654001491840577290)]:
        t = time.time(); r = gcd_is_one_gmp(n, k, l); t1 = time.time() - t
        print(n, r, "gmp %.3fs" % t1)
    print("ok")
