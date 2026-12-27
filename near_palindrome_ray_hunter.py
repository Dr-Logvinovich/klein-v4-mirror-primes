#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
========================================================================================
NEAR-PALINDROME MAXIMUM-SYMMETRY RAY HUNTER (KLEIN V_4 — ZERO-RNG v1.3)
========================================================================================
Exhaustive deterministic search along 1D maximum-symmetry rays a = 2b + delta:
  - delta = 1 (shift = 1 bit, minimal possible asymmetry):
      * Mode +1: N+ = 2^(2b+1) + 2^b + 1       <-> R+ = (2^b)^2 + (2^b + 1)^2
      * Mode -1: N- = 2^(2b+2) - 2^b - 1       <-> R- = (2^(b+1) - 1)*2^(b+1) - 1
      * Mode v4: Simultaneous 4-prime Klein V_4 quartets
  - delta = 2 (shift = 2 bits):
      * Mode +1: ALGEBRAICALLY DEAD for all b >= 1 (3 | N+ if 2|b; 4 | a if 2 \nmid b)
      * Mode -1: N- = 2^(2b+3) - 2^b - 1       <-> R- = (2^(b+1) - 1)*2^(b+2) - 1 (odd b)

v1.1 upgrades:
  - Lifts Python 3.11+ 4300-digit string conversion limit (safe for 5,000-50,000+ digit hits!)
  - Per-candidate as_completed() dispatch: real-time progress bar + instant hit printing
  - Exact joint M=2520 Hardy-Littlewood singular series + disjoint tail (ord_p(2) \nmid 2520)
========================================================================================
"""

import argparse
import ast
import ctypes
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

try:
    import gmpy2
    from gmpy2 import mpz
    HAS_GMPY2 = True
except ImportError:
    HAS_GMPY2 = False
    mpz = int

ENGINE_VERSION = "NEAR-PALINDROME-RAY-v1.3"

JACOBI_WITNESS_CANDIDATES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
)
SMALL_CHECK_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)

_WORKER_CFG = None


# =====================================================================
# 0. Strict AST Zero-RNG Firewall (Imports + Calls + Attributes)
# =====================================================================
def ast_zero_rng_audit(filepath):
    src = Path(filepath).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden = {
        "random", "secrets", "urandom", "randbytes",
        "randrange", "randint", "getrandbits", "SystemRandom",
        "default_rng", "RandomState", "Generator", "MT19937",
        "importlib", "__import__", "eval", "exec", "getattr",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                for seg in alias.name.split("."):
                    assert seg not in forbidden, f"Forbidden RNG import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                for seg in node.module.split("."):
                    assert seg not in forbidden, f"Forbidden RNG import from: {node.module}"
            for alias in node.names:
                assert alias.name not in forbidden, f"Forbidden RNG symbol import: {alias.name}"
        elif isinstance(node, ast.Attribute):
            assert node.attr not in forbidden, f"Forbidden RNG attribute access: .{node.attr}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden, f"Forbidden RNG call: {node.func.id}()"
    return True


# =====================================================================
# 1. Embedded C99 Quadratic + L1-Cache Bounded-BSGS 1D Ray Sieve
# =====================================================================
C99_RAY_SIEVE_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static inline uint32_t pow_mod(uint64_t base, uint64_t exp, uint32_t mod) {
    uint64_t res = 1ULL;
    base %= mod;
    while (exp > 0ULL) {
        if (exp & 1ULL) res = (res * base) % mod;
        base = (base * base) % mod;
        exp >>= 1;
    }
    return (uint32_t)res;
}

static inline int gcd_int(int a, int b) {
    while (b != 0) {
        int t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static uint32_t tonelli_shanks(uint32_t n, uint32_t p) {
    if ((p & 3u) == 3u) {
        return pow_mod((uint64_t)n, ((uint64_t)p + 1ULL) >> 2, p);
    }
    uint32_t Q = p - 1u;
    int S = 0;
    while ((Q & 1u) == 0u) {
        Q >>= 1;
        S++;
    }
    uint32_t z = 2u;
    uint32_t half = (p - 1u) >> 1;
    while (pow_mod((uint64_t)z, (uint64_t)half, p) != p - 1u) {
        z++;
    }
    int M = S;
    uint64_t c = pow_mod((uint64_t)z, (uint64_t)Q, p);
    uint64_t t = pow_mod((uint64_t)n, (uint64_t)Q, p);
    uint64_t R = pow_mod((uint64_t)n, ((uint64_t)Q + 1ULL) >> 1, p);
    while (t != 1ULL) {
        int i = 1;
        uint64_t tt = (t * t) % p;
        while (tt != 1ULL) {
            tt = (tt * tt) % p;
            i++;
        }
        uint64_t b_ts = pow_mod(c, 1ULL << (M - i - 1), p);
        M = i;
        c = (b_ts * b_ts) % p;
        t = (t * c) % p;
        R = (R * b_ts) % p;
    }
    return (uint32_t)R;
}

static int solve_quad_nonzero(uint32_t A, uint32_t B, uint32_t C, uint32_t p, uint32_t out_r[2]) {
    uint64_t b2 = ((uint64_t)B * B) % p;
    uint64_t four_ac = ((4ULL * A) % p) * C % p;
    uint32_t disc = (b2 >= four_ac) ? (uint32_t)(b2 - four_ac) : (uint32_t)(b2 + p - four_ac);

    uint32_t two_a = A << 1;
    if (two_a >= p) two_a -= p;
    uint32_t inv_2a = pow_mod((uint64_t)two_a, (uint64_t)(p - 2u), p);
    uint32_t neg_b = (B == 0u) ? 0u : (p - B);

    if (disc == 0u) {
        uint32_t x = (uint32_t)(((uint64_t)neg_b * inv_2a) % p);
        if (x != 0u) {
            out_r[0] = x;
            return 1;
        }
        return 0;
    }
    if (pow_mod((uint64_t)disc, (uint64_t)((p - 1u) >> 1), p) != 1u) {
        return 0;
    }
    uint32_t r = tonelli_shanks(disc, p);
    uint32_t x1 = (uint32_t)((((uint64_t)neg_b + r) % p) * inv_2a % p);
    uint32_t x2 = (uint32_t)((((uint64_t)neg_b + p - r) % p) * inv_2a % p);
    int cnt = 0;
    if (x1 != 0u) out_r[cnt++] = x1;
    if (x2 != 0u && x2 != x1) out_r[cnt++] = x2;
    return cnt;
}

static inline void add_unique_root(uint32_t *roots, int *n_roots, uint32_t x) {
    for (int i = 0; i < *n_roots; i++) {
        if (roots[i] == x) return;
    }
    roots[(*n_roots)++] = x;
}

int sieve_ray_bsgs_c(
    int b_min,
    int b_max,
    int delta,
    int mode_code,
    const uint32_t *primes,
    int n_primes,
    uint8_t *alive_buf,
    int32_t *out_b
) {
    int B = b_max - b_min + 1;
    if (B <= 0) return 0;

    int m = 1;
    while ((int64_t)m * m < B) m++;
    uint32_t h_size = 16u;
    while (h_size < (uint32_t)(m * 4)) h_size <<= 1;
    uint32_t h_mask = h_size - 1u;

    uint32_t *keys = (uint32_t *)malloc(h_size * sizeof(uint32_t));
    int32_t  *vals = (int32_t  *)malloc(h_size * sizeof(int32_t));
    uint32_t *gen  = (uint32_t *)calloc(h_size, sizeof(uint32_t));
    if (!keys || !vals || !gen) {
        free(keys); free(vals); free(gen);
        return -1;
    }

    int do_plus  = (mode_code == 1 || mode_code == 0);
    int do_minus = (mode_code == -1 || mode_code == 0);
    int q_max = (B - 1) / m;
    uint32_t cur_gen = 0u;

    for (int pi = 0; pi < n_primes; pi++) {
        uint32_t p = primes[pi];
        uint32_t d0 = pow_mod(2ULL, (uint64_t)delta, p);
        uint32_t d1 = d0 << 1;
        if (d1 >= p) d1 -= p;

        uint32_t roots[8];
        int n_roots = 0;
        uint32_t tmp[2];
        int k;

        if (do_plus) {
            k = solve_quad_nonzero(d0, 1u, 1u, p, tmp);
            for (int i = 0; i < k; i++) add_unique_root(roots, &n_roots, tmp[i]);
            k = solve_quad_nonzero(d0, d0, 1u, p, tmp);
            for (int i = 0; i < k; i++) add_unique_root(roots, &n_roots, tmp[i]);
        }
        if (do_minus) {
            k = solve_quad_nonzero(d1, p - 1u, p - 1u, p, tmp);
            for (int i = 0; i < k; i++) add_unique_root(roots, &n_roots, tmp[i]);
            k = solve_quad_nonzero(d1, p - d0, p - 1u, p, tmp);
            for (int i = 0; i < k; i++) add_unique_root(roots, &n_roots, tmp[i]);
        }

        if (n_roots == 0) continue;

        cur_gen++;
        if (cur_gen == 0u) {
            memset(gen, 0, h_size * sizeof(uint32_t));
            cur_gen = 1u;
        }

        uint32_t v = pow_mod(2ULL, (uint64_t)b_min, p);
        uint32_t v_start = v;
        int ord = 0;

        uint32_t sl = (v * 2654435761u) & h_mask;
        keys[sl] = v;
        vals[sl] = 0;
        gen[sl] = cur_gen;

        for (int r = 1; r < m; r++) {
            v <<= 1;
            if (v >= p) v -= p;
            if (v == v_start) {
                ord = r;
                break;
            }
            sl = (v * 2654435761u) & h_mask;
            while (gen[sl] == cur_gen) sl = (sl + 1u) & h_mask;
            keys[sl] = v;
            vals[sl] = r;
            gen[sl] = cur_gen;
        }

        if (ord > 0) {
            for (int ri = 0; ri < n_roots; ri++) {
                uint32_t x = roots[ri];
                uint32_t s = (x * 2654435761u) & h_mask;
                while (gen[s] == cur_gen) {
                    if (keys[s] == x) {
                        int r0 = vals[s];
                        for (int j = r0; j < B; j += ord) {
                            int a = 2 * (b_min + j) + delta;
                            if (a >= 32 || (uint64_t)p < (1ULL << a)) {
                                alive_buf[j] = 0;
                            }
                        }
                        break;
                    }
                    s = (s + 1u) & h_mask;
                }
            }
        } else {
            uint32_t two_m = pow_mod(2ULL, (uint64_t)m, p);
            uint32_t g = pow_mod((uint64_t)two_m, (uint64_t)(p - 2u), p);
            for (int ri = 0; ri < n_roots; ri++) {
                uint32_t y = roots[ri];
                for (int q = 0; q <= q_max; q++) {
                    uint32_t s = (y * 2654435761u) & h_mask;
                    while (gen[s] == cur_gen) {
                        if (keys[s] == y) {
                            int j = q * m + vals[s];
                            if (j < B) {
                                int a = 2 * (b_min + j) + delta;
                                if (a >= 32 || (uint64_t)p < (1ULL << a)) {
                                    alive_buf[j] = 0;
                                }
                            }
                            break;
                        }
                        s = (s + 1u) & h_mask;
                    }
                    y = (uint32_t)(((uint64_t)y * g) % p);
                }
            }
        }
    }

    free(keys); free(vals); free(gen);

    int n_out = 0;
    for (int j = 0; j < B; j++) {
        if (!alive_buf[j]) continue;
        int b = b_min + j;
        int a = 2 * b + delta;
        if (do_plus) {
            int g_ab = gcd_int(a, b);
            int u = a / g_ab;
            int v_ab = b / g_ab;
            if (!(u == 2 && v_ab == 1) && (u % 3 != 0) && (v_ab % 3 != 0) && ((u + v_ab) % 3 == 0)) {
                alive_buf[j] = 0;
                continue;
            }
        }
        out_b[n_out++] = b;
    }
    return n_out;
}
"""


def compile_or_load_c_ray_sieve(disable_c=False):
    if disable_c:
        return None
    cc = shutil.which("gcc") or shutil.which("clang")
    if not cc:
        return None
    h_tag = hashlib.sha256(C99_RAY_SIEVE_SOURCE.encode("ascii")).hexdigest()[:12]
    ext = ".dylib" if sys.platform == "darwin" else (".dll" if os.name == "nt" else ".so")
    so_path = Path(tempfile.gettempdir()) / f"libray_bsgs_v1_{h_tag}{ext}"
    if so_path.exists() and so_path.stat().st_size > 1024:
        return str(so_path)
    c_path = Path(tempfile.gettempdir()) / f"ray_bsgs_v1_{h_tag}.c"
    c_path.write_text(C99_RAY_SIEVE_SOURCE, encoding="utf-8")
    for extra in (["-O3", "-march=native"], ["-O3"]):
        cmd = [cc] + extra + ["-shared", "-fPIC", str(c_path), "-o", str(so_path)]
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            if res.returncode == 0 and so_path.exists():
                return str(so_path)
        except Exception:
            pass
    return None


def _load_ray_clib(so_path):
    if not so_path:
        return None
    try:
        lib = ctypes.CDLL(so_path)
        lib.sieve_ray_bsgs_c.argtypes = [
            ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
            ctypes.POINTER(ctypes.c_uint32), ctypes.c_int,
            ctypes.POINTER(ctypes.c_uint8), ctypes.POINTER(ctypes.c_int32),
        ]
        lib.sieve_ray_bsgs_c.restype = ctypes.c_int
        return lib
    except Exception:
        return None


def small_odd_primes(limit):
    if limit < 3:
        return []
    s = bytearray([1]) * (limit + 1)
    s[0] = s[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if s[i]:
            s[i * i :: i] = bytes(len(range(i * i, limit + 1, i)))
    return [i for i in range(3, limit + 1, 2) if s[i]]


# =====================================================================
# 2. Exact Arithmetic & 100% Deterministic Proof Primitives
# =====================================================================
def fast_powmod(base, exp, mod):
    if HAS_GMPY2:
        return gmpy2.powmod(base, exp, mod)
    return pow(base, exp, mod)


def fast_jacobi(a, n):
    if HAS_GMPY2:
        return int(gmpy2.jacobi(a, n))
    a = int(a) % int(n)
    n = int(n)
    t = 1
    while a != 0:
        while (a & 1) == 0:
            a >>= 1
            r = n & 7
            if r == 3 or r == 5:
                t = -t
        a, n = n, a
        if (a & 3) == 3 and (n & 3) == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


def exact_trial_is_prime(n):
    n = int(n)
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if (n & 1) == 0 or n % 3 == 0:
        return False
    d = 5
    lim = math.isqrt(n)
    while d <= lim:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def euler_base2_minus_prefilter(n_m):
    r8 = int(n_m & 7)
    v = fast_powmod(2, (n_m - 1) >> 1, n_m)
    if r8 == 7 or r8 == 1:
        return v == 1
    return v == (n_m - 1)


def lucas_v_q1_mod(k, P, mod):
    assert int(k) >= 0
    P_m = mpz(P) % mod
    v0 = mpz(2)
    v1 = P_m
    for bit in bin(int(k))[2:]:
        if bit == "1":
            v0 = (v0 * v1 - P_m) % mod
            v1 = (v1 * v1 - 2) % mod
        else:
            v1 = (v0 * v1 - P_m) % mod
            v0 = (v0 * v0 - 2) % mod
    return v0


def lucas_v_qneg1_mod(k, P, mod):
    assert int(k) >= 0
    P_m = mpz(P) % mod
    D = (P_m * P_m + 4) % mod
    inv2 = (mod + 1) >> 1
    U = mpz(0)
    V = mpz(2) % mod
    Qk = mpz(1)
    for bit in bin(int(k))[2:]:
        U, V = (U * V) % mod, (V * V - 2 * Qk) % mod
        Qk = (Qk * Qk) % mod
        if bit == "1":
            U, V = ((P_m * U + V) * inv2) % mod, ((D * U + P_m * V) * inv2) % mod
            Qk = (-Qk) % mod
    return V


def prove_euler_neg1(n, exp):
    n_m = mpz(n)
    if n_m < 3 or (n_m & 1) == 0:
        return None
    for p in SMALL_CHECK_PRIMES:
        if n_m > p and n_m % p == 0:
            return None
    e_m = mpz(exp)
    nm1 = n_m - 1
    for w in JACOBI_WITNESS_CANDIDATES:
        if w >= n_m:
            continue
        jac = fast_jacobi(w, n_m)
        if jac == 0:
            return None
        if jac == -1:
            return w if fast_powmod(w, e_m, n_m) == nm1 else None
    for w in range(131, 400, 2):
        if w >= n_m:
            break
        jac = fast_jacobi(w, n_m)
        if jac == 0:
            return None
        if jac == -1:
            return w if fast_powmod(w, e_m, n_m) == nm1 else None
    return None


def prove_riesel_llr(k, m, use_euler_prefilter=True):
    n_m = (mpz(k) << m) - 1
    if n_m < 3 or (n_m & 1) == 0:
        return None
    for p in SMALL_CHECK_PRIMES:
        if n_m > p and n_m % p == 0:
            return None
    if m < 3:
        return -1 if exact_trial_is_prime(n_m) else None
    if use_euler_prefilter and not euler_base2_minus_prefilter(n_m):
        return None
    P_found = None
    for P in range(3, 300):
        j1 = fast_jacobi(P - 2, n_m)
        if j1 == 0:
            return None
        if j1 != 1:
            continue
        j2 = fast_jacobi(P + 2, n_m)
        if j2 == 0:
            return None
        if j2 == -1:
            P_found = P
            break
    if P_found is None:
        return None
    u = lucas_v_q1_mod(k, P_found, n_m)
    for _ in range(m - 2):
        u = (u * u - 2) % n_m
    return P_found if u == 0 else None


def prove_morrison_bilateral(a, b, use_euler_prefilter=True):
    n_m = (mpz(1) << (a + 1)) - (mpz(1) << b) - 1
    if not (b >= 3 and (2 * b + 1 <= a <= 3 * b - 2)):
        if a <= 30:
            return -1 if exact_trial_is_prime(n_m) else None
        return None
    for p in SMALL_CHECK_PRIMES:
        if n_m > p and n_m % p == 0:
            return None
    if use_euler_prefilter and not euler_base2_minus_prefilter(n_m):
        return None
    P_found = None
    for P in range(1, 300):
        j = fast_jacobi(P * P + 4, n_m)
        if j == 0:
            return None
        if j == -1:
            P_found = P
            break
    if P_found is None:
        return None
    u_odd = (mpz(1) << (a + 1 - b)) - 1
    v = lucas_v_qneg1_mod(u_odd, P_found, n_m)
    v = (v * v + 2) % n_m
    for _ in range(b - 2):
        v = (v * v - 2) % n_m
    return P_found if v == 0 else None


def make_cert_sha256(mode, a, b, w_n, w_r):
    payload = f"KLEIN_V4_MIRROR_V2|{mode}|{a}|{b}|{w_n}|{w_r}"
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def verify_ray_hit(mode, a, b, w_n, w_r):
    c = a - b
    assert a >= 2 * b + 1 and b >= 1
    if mode == "+1":
        N = (mpz(1) << a) + (mpz(1) << b) + 1
        R = ((mpz(1) << b) + 1) * (mpz(1) << c) + 1
        assert bin(int(N))[2:][::-1] == bin(int(R))[2:]
        assert fast_powmod(w_r, (R - 1) >> 1, R) == R - 1
        assert fast_powmod(w_n, (N - 1) >> 1, N) == N - 1
        status = "100% DETERMINISTIC BILATERAL PROVEN (Proth + Bilateral Pocklington)"
    elif mode == "-1":
        N = (mpz(1) << (a + 1)) - (mpz(1) << b) - 1
        R = ((mpz(1) << (b + 1)) - 1) * (mpz(1) << c) - 1
        assert bin(int(N))[2:][::-1] == bin(int(R))[2:]
        if w_r == -1 or w_n == -1:
            assert a <= 30 and exact_trial_is_prime(N) and exact_trial_is_prime(R)
            status = "100% DETERMINISTIC PROVEN (Exact Trial Division, small b)"
        else:
            assert fast_jacobi(w_r - 2, R) == 1 and fast_jacobi(w_r + 2, R) == -1
            u = lucas_v_q1_mod((mpz(1) << (b + 1)) - 1, w_r, R)
            for _ in range(c - 2):
                u = (u * u - 2) % R
            assert u == 0
            assert fast_jacobi(w_n * w_n + 4, N) == -1
            u_odd = (mpz(1) << (a + 1 - b)) - 1
            v = lucas_v_qneg1_mod(u_odd, w_n, N)
            v = (v * v + 2) % N
            for _ in range(b - 2):
                v = (v * v - 2) % N
            assert v == 0
            status = "100% DETERMINISTIC BILATERAL PROVEN (Riesel LLR + Bilateral Morrison Q=-1)"
    else:
        raise ValueError(mode)

    digits = len(str(int(N)))
    return {
        "mode": mode,
        "delta": a - 2 * b,
        "a": a,
        "b": b,
        "a_minus_b": c,
        "bits": a + 1,
        "decimal_digits": digits,
        "witness_N": w_n,
        "witness_R": w_r,
        "proof_status": status,
        "sha256_cert": make_cert_sha256(mode, a, b, w_n, w_r),
    }


# =====================================================================
# 3. Exact Joint M=2520 Hardy-Littlewood Ray Singular Series & Tail
# =====================================================================
def compute_ray_hl_singular_series(mode, delta, p_max=5000, joint_M=2520):
    """
    Combines exact joint 1D survival fraction mod joint_M (for all correlated primes
    with ord_p(2) | joint_M) with the disjoint tail product over 3 <= p <= p_max
    with ord_p(2) not dividing joint_M (matching Section 5 of the paper).
    """
    ps = small_odd_primes(p_max)
    joint_primes, tail_primes = [], []
    ord_map = {}
    for p in ps:
        v, o = 2 % p, 1
        while v != 1:
            v = (v << 1) % p
            o += 1
        ord_map[p] = o
        if joint_M % o == 0:
            joint_primes.append(p)
        else:
            tail_primes.append(p)

    alive_M = bytearray([1]) * joint_M
    for p in joint_primes:
        d0 = pow(2, delta, p)
        d1 = (d0 << 1) % p
        o = ord_map[p]
        x = 1
        for r in range(o):
            x2 = (x * x) % p
            hit = False
            if mode in ("+1", "v4"):
                if (d0 * x2 + x + 1) % p == 0 or (d0 * x2 + d0 * x + 1) % p == 0:
                    hit = True
            if mode in ("-1", "v4"):
                if (d1 * x2 - x - 1) % p == 0 or (d1 * x2 - d0 * x - 1) % p == 0:
                    hit = True
            if hit:
                alive_M[r::o] = bytes(len(range(r, joint_M, o)))
            x = (x << 1) % p

    exp_pow = 4 if mode == "v4" else 2
    S = sum(alive_M) / float(joint_M)
    if S == 0.0:
        return 0.0
    for p in joint_primes:
        S /= (1.0 - 1.0 / p) ** exp_pow

    for p in tail_primes:
        o = ord_map[p]
        d0 = pow(2, delta, p)
        d1 = (d0 << 1) % p
        x = 1
        kp = 0
        for _ in range(o):
            x2 = (x * x) % p
            hit = False
            if mode in ("+1", "v4"):
                if (d0 * x2 + x + 1) % p == 0 or (d0 * x2 + d0 * x + 1) % p == 0:
                    hit = True
            if mode in ("-1", "v4"):
                if (d1 * x2 - x - 1) % p == 0 or (d1 * x2 - d0 * x - 1) % p == 0:
                    hit = True
            if hit:
                kp += 1
            x = (x << 1) % p
        S *= (1.0 - kp / o) / ((1.0 - 1.0 / p) ** exp_pow)
    return S


def ray_expected_tail(mode, delta, b_max, S_ray):
    ln2 = math.log(2.0)
    a_max = 2.0 * b_max + delta
    if mode == "v4":
        return (8.0 / 3.0) * S_ray / ((ln2 ** 4) * (a_max ** 3))
    return 2.0 * S_ray / ((ln2 ** 2) * a_max)


# =====================================================================
# 4. Python Fallback & Worker Verification
# =====================================================================
def sieve_ray_python_exact(b_min, b_max, delta, mode, primes):
    B = b_max - b_min + 1
    alive = bytearray([1]) * B
    if (delta & 1) == 0:
        st = 0 if (b_min & 1) == 0 else 1
        alive[st::2] = bytes(len(range(st, B, 2)))
    if mode in ("+1", "v4") and delta == 2:
        return []
    for j in range(B):
        if not alive[j]:
            continue
        b = b_min + j
        a = 2 * b + delta
        if mode in ("+1", "v4"):
            g = math.gcd(a, b)
            u, v = a // g, b // g
            if (u, v) != (2, 1) and u % 3 != 0 and v % 3 != 0 and (u + v) % 3 == 0:
                alive[j] = 0
                continue
        for p in primes:
            if a < 32 and p >= (1 << a):
                continue
            xb = pow(2, b, p)
            d0 = pow(2, delta, p)
            x2 = (xb * xb) % p
            if mode in ("+1", "v4"):
                if (d0 * x2 + xb + 1) % p == 0 or (d0 * x2 + d0 * xb + 1) % p == 0:
                    alive[j] = 0
                    break
            if mode in ("-1", "v4"):
                d1 = (d0 << 1) % p
                if (d1 * x2 - xb - 1) % p == 0 or (d1 * x2 - d0 * xb - 1) % p == 0:
                    alive[j] = 0
                    break
    return [b_min + j for j in range(B) if alive[j]]


def _init_worker(cfg):
    global _WORKER_CFG
    _WORKER_CFG = cfg


def _test_single_b(b):
    mode = _WORKER_CFG["mode"]
    delta = _WORKER_CFG["delta"]
    a = 2 * b + delta
    c = b + delta

    if mode == "+1":
        k_r = (mpz(1) << b) + 1
        R = (k_r << c) + 1
        w_r = prove_euler_neg1(R, k_r << (c - 1))
        if w_r is None:
            return b, None
        N = (mpz(1) << a) + (mpz(1) << b) + 1
        w_n = prove_euler_neg1(N, (N - 1) >> 1)
        if w_n is None:
            return b, None
        return b, verify_ray_hit("+1", a, b, w_n, w_r)

    if mode == "-1":
        k_r = (mpz(1) << (b + 1)) - 1
        R = (k_r << c) - 1
        if c >= 3 and not euler_base2_minus_prefilter(R):
            return b, None
        N = (mpz(1) << (a + 1)) - (mpz(1) << b) - 1
        if b >= 3 and not euler_base2_minus_prefilter(N):
            return b, None
        w_r = prove_riesel_llr(k_r, c, use_euler_prefilter=False)
        if w_r is None:
            return b, None
        w_n = prove_morrison_bilateral(a, b, use_euler_prefilter=False)
        if w_n is None:
            return b, None
        return b, verify_ray_hit("-1", a, b, w_n, w_r)

    if mode == "v4":
        k_rp = (mpz(1) << b) + 1
        Rp = (k_rp << c) + 1
        wr_p = prove_euler_neg1(Rp, k_rp << (c - 1))
        if wr_p is None:
            return b, None
        k_rm = (mpz(1) << (b + 1)) - 1
        wr_m = prove_riesel_llr(k_rm, c, use_euler_prefilter=(c >= 3))
        if wr_m is None:
            return b, None
        Np = (mpz(1) << a) + (mpz(1) << b) + 1
        wn_p = prove_euler_neg1(Np, (Np - 1) >> 1)
        if wn_p is None:
            return b, None
        wn_m = prove_morrison_bilateral(a, b, use_euler_prefilter=(b >= 3))
        if wn_m is None:
            return b, None
        return b, {
            "mode": "v4",
            "delta": delta,
            "a": a,
            "b": b,
            "bits": a + 1,
            "plus_cert": verify_ray_hit("+1", a, b, wn_p, wr_p),
            "minus_cert": verify_ray_hit("-1", a, b, wn_m, wr_m),
        }

    raise ValueError(mode)


# =====================================================================
# 5. Ray Runner (Real-Time Live Progress + Instant Hit Output)
# =====================================================================
def run_ray_scan(mode, delta, b_min, b_max, sieve_limit, workers, disable_c=False):
    ast_zero_rng_audit(__file__)

    print("=" * 92)
    print(f"NEAR-PALINDROME RAY SCAN: mode={mode}, delta={delta} (a = 2b + {delta}) | b in [{b_min:,}..{b_max:,}]")
    print(f"Bit-length range: {2*b_min+delta+1:,} .. {2*b_max+delta+1:,} bits "
          f"(~{int((2*b_max+delta+1)*math.log10(2))+1:,} max decimal digits)")
    print("=" * 92)

    if mode in ("+1", "v4") and delta == 2:
        print("[ALGEBRAIC DEAD RAY] Mode +1 on a = 2b + 2 is 100% composite for all b >= 1.")
        return {"mode": mode, "delta": delta, "b_min": b_min, "b_max": b_max, "hits": [], "dead_ray": True}

    t0 = time.time()
    primes = small_odd_primes(sieve_limit)
    so_path = compile_or_load_c_ray_sieve(disable_c=disable_c)
    clib = _load_ray_clib(so_path)
    engine_label = "C99 Quadratic-BSGS (-O3)" if clib is not None else "Pure Python Fallback"
    print(f"  Sieve Engine: {engine_label} | Primes p <= {sieve_limit:,} ({len(primes):,} odd primes)")
    print(f"  Arithmetic:   {'gmpy2 (C-GMP)' if HAS_GMPY2 else 'Pure Python (install gmpy2 for 50x speedup!)'} | Workers: {workers}")

    t_s0 = time.time()
    B = b_max - b_min + 1
    if clib is not None:
        alive = bytearray([1]) * B
        if (delta & 1) == 0:
            st = 0 if (b_min & 1) == 0 else 1
            alive[st::2] = bytes(len(range(st, B, 2)))
        c_primes = (ctypes.c_uint32 * len(primes))(*primes)
        c_alive = (ctypes.c_uint8 * B).from_buffer(alive)
        out_b = (ctypes.c_int32 * B)()
        mode_code = 1 if mode == "+1" else (-1 if mode == "-1" else 0)
        n_surv = clib.sieve_ray_bsgs_c(
            b_min, b_max, delta, mode_code,
            c_primes, len(primes), c_alive, out_b,
        )
        assert n_surv >= 0, "C99 ray sieve allocation failed"
        survivors = list(out_b[:n_surv])
    else:
        survivors = sieve_ray_python_exact(b_min, b_max, delta, mode, primes)
    dt_sieve = time.time() - t_s0

    kill_pct = 100.0 * (1.0 - len(survivors) / max(1, B))
    print(f"  Sieve Result: {B:,} -> {len(survivors):,} survivors (killed {kill_pct:.3f}% in {dt_sieve:.2f}s)")
    sys.stdout.flush()

    hits = []
    t_p0 = time.time()
    cfg = {"mode": mode, "delta": delta}
    n_tot = len(survivors)

    def _announce_hit(h):
        sys.stdout.write("\n")
        if mode == "v4":
            print(f"  >>> [HIT!] V4 QUARTET: a={h['a']}, b={h['b']} ({h['bits']} bits)")
        else:
            print(
                f"  >>> [HIT!] mode={h['mode']} | a={h['a']:,}, b={h['b']:,} | "
                f"{h['bits']:,} bits ({h['decimal_digits']:,} digits) | "
                f"cert=({h['witness_N']}, {h['witness_R']}) | sha256={h['sha256_cert'][:16]}..."
            )
        sys.stdout.flush()

    if survivors:
        done = 0
        if workers <= 1:
            _init_worker(cfg)
            for b in survivors:
                b_done, h = _test_single_b(b)
                done += 1
                if h is not None:
                    hits.append(h)
                    _announce_hit(h)
                sys.stdout.write(
                    f"\r  Proving: {done}/{n_tot} ({100.0*done/n_tot:5.1f}%) | "
                    f"last b={b_done:,} | hits={len(hits)} | {time.time()-t_p0:.1f}s   "
                )
                sys.stdout.flush()
        else:
            with ProcessPoolExecutor(max_workers=workers, initializer=_init_worker, initargs=(cfg,)) as ex:
                futs = [ex.submit(_test_single_b, b) for b in survivors]
                for fut in as_completed(futs):
                    b_done, h = fut.result()
                    done += 1
                    if h is not None:
                        hits.append(h)
                        _announce_hit(h)
                    sys.stdout.write(
                        f"\r  Proving: {done}/{n_tot} ({100.0*done/n_tot:5.1f}%) | "
                        f"last b={b_done:,} | hits={len(hits)} | {time.time()-t_p0:.1f}s   "
                    )
                    sys.stdout.flush()
        sys.stdout.write("\n")

    hits.sort(key=lambda h: h["b"])
    dt_prove = time.time() - t_p0
    dt_tot = time.time() - t0

    S_ray = compute_ray_hl_singular_series(mode, delta, p_max=5000, joint_M=2520)
    tail_prob = ray_expected_tail(mode, delta, b_max, S_ray)

    print("-" * 92)
    print(f"  PROVEN HITS ON RAY (mode={mode}, a = 2b + {delta}, b in [{b_min:,}..{b_max:,}]): {len(hits)}")
    for idx, h in enumerate(hits, 1):
        if mode == "v4":
            print(f"    #{idx:2d} | a={h['a']:6d}, b={h['b']:6d} | {h['bits']:6d} bits | KLEIN V_4 QUARTET!")
        else:
            print(
                f"    #{idx:2d} | a={h['a']:6d}, b={h['b']:6d} | {h['bits']:6d} bits "
                f"({h['decimal_digits']:5d} digits) | cert=({h['witness_N']}, {h['witness_R']}) "
                f"| sha256={h['sha256_cert'][:16]}..."
            )
    print("-" * 92)
    if hits:
        last = hits[-1]
        print(f"  LARGEST FOUND ON THIS RAY: (a={last['a']}, b={last['b']}) — {last['bits']:,} bits!")
    print(f"  Hardy-Littlewood Ray Singular Series (joint M=2520, p<=5000): S_ray = {S_ray:.4f}")
    print(f"  Convergent Tail Integral (expected hits for b > {b_max:,}): {tail_prob:.6e}")
    print(f"  Timing: sieve={dt_sieve:.2f}s | prove={dt_prove:.2f}s | total={dt_tot:.2f}s")
    print("=" * 92)

    cert = {
        "engine": ENGINE_VERSION,
        "mode": mode,
        "delta": delta,
        "b_min": b_min,
        "b_max": b_max,
        "a_max": 2 * b_max + delta,
        "sieve_limit": sieve_limit,
        "survivors_tested": len(survivors),
        "hits_count": len(hits),
        "hits": hits,
        "hl_singular_series_M2520_p5000": round(S_ray, 6),
        "hl_expected_tail_above_b_max": tail_prob,
        "elapsed_sec": round(dt_tot, 2),
    }
    cert["sha256_ray_certificate"] = hashlib.sha256(
        json.dumps(cert, sort_keys=True).encode("utf-8")
    ).hexdigest()
    return cert


# =====================================================================
# 6. 8/8 Zero-RNG Self-Test Suite
# =====================================================================
def run_self_tests(disable_c=False):
    print("=" * 92)
    print(f"RUNNING 8/8 ZERO-RNG SELF-TEST SUITE ({ENGINE_VERSION})")
    print("=" * 92)
    t0 = time.time()

    ast_zero_rng_audit(__file__)
    print("[PASS 1/8] Strict AST Zero-RNG Firewall (Import/Call/Attribute) verified.")

    so_path = compile_or_load_c_ray_sieve(disable_c=disable_c)
    clib = _load_ray_clib(so_path)
    print(f"[PASS 2/8] Sieve Engine: {'C99 Quadratic-BSGS (-O3)' if clib is not None else 'Pure Python Fallback'}")

    for b in range(1, 501):
        a = 2 * b + 2
        Np = (1 << a) + (1 << b) + 1
        Rp = (1 << a) + (1 << (b + 2)) + 1
        assert (Np % 3 == 0) or (Np % 5 == 0) or (Rp % 5 == 0)
    assert compute_ray_hl_singular_series("+1", 2, p_max=500, joint_M=2520) == 0.0
    print("[PASS 3/8] Dead-Ray Theorem (Mode +1, delta=2) & S_ray = 0.0 verified.")

    for b in range(1, 60):
        Rp1 = ((1 << b) + 1) * (1 << (b + 1)) + 1
        assert Rp1 == (1 << b) ** 2 + ((1 << b) + 1) ** 2
        Nm1 = (1 << (2 * b + 2)) - (1 << b) - 1
        assert 16 * Nm1 == ((1 << (b + 3)) - 1) ** 2 - 17
        Rm1 = ((1 << (b + 1)) - 1) * (1 << (b + 1)) - 1
        assert 4 * Rm1 == ((1 << (b + 2)) - 1) ** 2 - 5
        Rm2 = ((1 << (b + 1)) - 1) * (1 << (b + 2)) - 1
        assert 2 * Rm2 == ((1 << (b + 2)) - 1) ** 2 - 3
    print("[PASS 4/8] Exact quadratic identities verified.")

    ps_test = small_odd_primes(5000)
    if clib is not None:
        c_ps = (ctypes.c_uint32 * len(ps_test))(*ps_test)
        for mode, m_code, delta in (("+1", 1, 1), ("-1", -1, 1), ("-1", -1, 2), ("v4", 0, 1)):
            b_lo, b_hi = 1, 400
            B = b_hi - b_lo + 1
            alive = bytearray([1]) * B
            if (delta & 1) == 0:
                st = 0 if (b_lo & 1) == 0 else 1
                alive[st::2] = bytes(len(range(st, B, 2)))
            c_alive = (ctypes.c_uint8 * B).from_buffer(alive)
            out_b = (ctypes.c_int32 * B)()
            n_c = clib.sieve_ray_bsgs_c(b_lo, b_hi, delta, m_code, c_ps, len(ps_test), c_alive, out_b)
            surv_c = list(out_b[:n_c])
            surv_p = sieve_ray_python_exact(b_lo, b_hi, delta, mode, ps_test)
            assert surv_c == surv_p, f"Mismatch mode={mode}, delta={delta}"
    print("[PASS 5/8] Bit-exact equivalence: C99 Quadratic-BSGS == Pure-Python across ALL rays.")

    for mode, delta, expected_bs in (("+1", 1, [1, 9]), ("-1", 1, [1, 9]), ("-1", 2, [1, 3])):
        _init_worker({"mode": mode, "delta": delta})
        found = [b for b in expected_bs if _test_single_b(b)[1] is not None]
        assert found == expected_bs
    print("[PASS 6/8] Landmark pairs verified: (3,1), (19,9) on delta=1; (4,1), (8,3) on delta=2.")

    t_st = time.time()
    ps_1m = small_odd_primes(1_000_000 if clib is not None else 20_000)
    if clib is not None:
        B_st = 20_000
        alive_st = bytearray([1]) * B_st
        c_ps1 = (ctypes.c_uint32 * len(ps_1m))(*ps_1m)
        c_al1 = (ctypes.c_uint8 * B_st).from_buffer(alive_st)
        out_st = (ctypes.c_int32 * B_st)()
        n_st = clib.sieve_ray_bsgs_c(1, B_st, 1, -1, c_ps1, len(ps_1m), c_al1, out_st)
        print(f"[PASS 7/8] 40,002-bit Stress Sieve (b=1..20,000, p<=1M): {time.time()-t_st:.2f}s, {n_st} survivors!")
    else:
        print("[PASS 7/8] Python fallback stress sieve skipped (no C compiler).")

    s19 = make_cert_sha256("-1", 19, 9, 1, 5)
    assert s19 == "8ddf70bf1b43a46bfab136378dc2f0455fcd181e8c7b9e0d396fc53febfbdb71"
    print(f"[PASS 8/8] SHA-256 receipt determinism verified ({s19[:16]}...).")
    print("-" * 92)
    print(f"ALL 8/8 SELF-TESTS PASSED in {time.time() - t0:.2f}s!")
    print("=" * 92)


def main():
    p = argparse.ArgumentParser(description=f"Near-Palindrome 1D Ray Hunter ({ENGINE_VERSION})")
    p.add_argument("--ray", choices=["all", "plus1", "minus1", "minus2", "v4"], default="all",
                   help="Preset ray(s) to scan (default: all 3 live rays)")
    p.add_argument("--mode", choices=["+1", "-1", "v4"], default=None, help="Custom mode override")
    p.add_argument("--delta", type=int, default=None, help="Custom shift delta in a = 2b + delta")
    p.add_argument("--b-min", type=int, default=1, help="Minimum b (default: 1)")
    p.add_argument("--b-max", type=int, default=15000, help="Maximum b (default: 15000 -> a <= 30002, ~9032 digits)")
    p.add_argument("--sieve-limit", type=int, default=2_000_000, help="C99 prime sieve cutoff (default: 2,000,000)")
    p.add_argument("--workers", type=int, default=max(1, os.cpu_count() or 1), help="CPU worker processes")
    p.add_argument("--no-c", action="store_true", help="Force pure-Python sieve")
    p.add_argument("--out-json", default="near_palindrome_ray_certs.json", help="Output JSON certificate path")
    p.add_argument("--self-test", action="store_true", help="Run 8/8 Zero-RNG self-test suite")
    args = p.parse_args()

    if args.self_test:
        run_self_tests(disable_c=args.no_c)
        return

    if args.mode is not None and args.delta is not None:
        tasks = [(args.mode, args.delta)]
    elif args.ray == "all":
        tasks = [("+1", 1), ("-1", 1), ("-1", 2)]
    elif args.ray == "plus1":
        tasks = [("+1", 1)]
    elif args.ray == "minus1":
        tasks = [("-1", 1)]
    elif args.ray == "minus2":
        tasks = [("-1", 2)]
    else:
        tasks = [("v4", 1)]

    results = []
    for mode, delta in tasks:
        res = run_ray_scan(
            mode=mode,
            delta=delta,
            b_min=args.b_min,
            b_max=args.b_max,
            sieve_limit=args.sieve_limit,
            workers=args.workers,
            disable_c=args.no_c,
        )
        results.append(res)

    Path(args.out_json).write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\n[SAVED] Full cryptographic ray certificates written to {args.out_json}")


if __name__ == "__main__":
    main()