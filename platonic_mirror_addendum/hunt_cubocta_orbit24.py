#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
========================================================================================
CUBOCTAHEDRAL M=24 (6 + 12 = 18 ORBITS) & 3D GALOIS CUBE HUNTER (v2.3.0)
(Standalone | Zero-RNG | Embedded C99 -O3 Sieve + Optional gmpy2 | Multiprocessing | SHA-256)
========================================================================================
Authors:     Victor Logvinovich (ORCID: 0009-0007-2040-6955, lomakez@icloud.com)
             Jean-Claude Perez (ORCID: 0000-0001-6446-2042, jeanclaudeperez2@gmail.com)
Repository:  https://github.com/Dr-Logvinovich/klein-v4-mirror-primes
License:     MIT License (Open Science, Deterministic, Zero-RNG, p = 0)

QUICK EXAMPLES (MacBook Pro / Linux / Google Colab):
  python3 hunt_cubocta_orbit24.py --self-test
  python3 hunt_cubocta_orbit24.py --list-orbits
  python3 hunt_cubocta_orbit24.py --all-orbits --a-max 600 --out cubocta_orbit24_census.json
  python3 hunt_cubocta_orbit24.py --only-open --a-min 10 --a-max 8000 --sieve-limit 200000 --workers 4 --out open_orbits_hits.json
  python3 hunt_cubocta_orbit24.py --orbit 15,17,22 --modes goldbach,-1,+1,antisense+,antisense-,comp --a-min 10 --a-max 10000 --sieve-limit 300000 --workers 4
  python3 hunt_cubocta_orbit24.py --hunt-icosa-cube --k-max 1000 --out icosa_cubes_8p.json
  python3 hunt_cubocta_orbit24.py --hunt-equatorial-cube --floor 19 --out eq_cube_a19.json
  python3 hunt_cubocta_orbit24.py --verify-archive cubocta_orbit24_census.json
"""

import argparse
import ast
import concurrent.futures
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

ENGINE_VERSION = "v2.3.0-CUBOCTA-ORBIT24-HUNTER-ZERO-RNG"
AUTHOR_NAME = "Victor Logvinovich & Jean-Claude Perez"
AUTHOR_ORCID = "0009-0007-2040-6955 / 0000-0001-6446-2042"
REPO_URL = "https://github.com/Dr-Logvinovich/klein-v4-mirror-primes"

SMALL_CHECK_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
JACOBI_CANDIDATES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
)
MR_DET_13_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
MR_DET_13_LIMIT = 3317044064679887385961981

MODE_TO_ID = {
    "goldbach": 0,    # (R+, R-)  full triangle 1 <= b < a/2 [Proth + Riesel LLR]
    "+1": 1,          # (N+, R+)  cubic band (a+2)/3 <= b <= (a-1)/2 [BLS3 + Proth]
    "-1": 2,          # (N-, R-)  cubic band max(3,(a+4)/3) <= b <= (a-1)/2 [Morrison + LLR]
    "antisense+": 3,  # (N+, R-)  cubic band (a+2)/3 <= b <= (a-1)/2 [BLS3 + LLR]
    "antisense-": 4,  # (N-, R+)  cubic band max(3,(a+4)/3) <= b <= (a-1)/2 [Morrison + Proth]
    "comp": 5,        # (N+, N-)  cubic band max(3,(a+4)/3) <= b <= (a-1)/2 [BLS3 + Morrison]
    "v4": 6,          # (N+, R+, N-, R-) all 4 primes [BLS3 + Proth + Morrison + LLR]
}

# Known open orbits in a <= 2500 (default target for --only-open)
OPEN_ORBITS_DEFAULT = [(15, 17, 22), (15, 5, 10)]


# =====================================================================
# 0. Hardened AST Zero-RNG Firewall
# =====================================================================
def ast_zero_rng_audit_source(src_text):
    tree = ast.parse(src_text)
    forbidden = {
        "random", "secrets", "urandom", "getrandom",
        "randbytes", "randrange", "randint", "randbelow",
        "choice", "shuffle", "SystemRandom",
        "default_rng", "RandomState", "Generator", "MT19937", "PCG64",
        "importlib", "__import__", "eval", "exec", "getattr",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                for seg in alias.name.split("."):
                    assert seg not in forbidden, f"Forbidden import: {alias.name}"
                if alias.asname:
                    assert alias.asname not in forbidden, f"Forbidden alias: {alias.asname}"
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                for seg in node.module.split("."):
                    assert seg not in forbidden, f"Forbidden import from: {node.module}"
            for alias in node.names:
                assert alias.name not in forbidden, f"Forbidden symbol: {alias.name}"
                if alias.asname:
                    assert alias.asname not in forbidden, f"Forbidden alias: {alias.asname}"
        elif isinstance(node, ast.Attribute):
            assert node.attr not in forbidden, f"Forbidden attribute: .{node.attr}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden, f"Forbidden call: {node.func.id}()"
    return True


def ast_zero_rng_audit_file(filepath):
    return ast_zero_rng_audit_source(Path(filepath).read_text(encoding="utf-8"))


# =====================================================================
# 1. Embedded C99 (-O3) Sieve for Cuboctahedral M=24 Orbits
# =====================================================================
C99_CUBOCTA24_SRC = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

int sieve_orbit24_c(
    int a0, int b0, int c0, int a_lo, int a_hi, int mode, int full_tri,
    const uint32_t *primes, int n_primes,
    int32_t *out_a, int32_t *out_b, int max_out
) {
    if (a_lo < 5) a_lo = 5;
    int a_first = a_lo + ((a0 - (a_lo % 24) + 24) % 24);
    if (a_first > a_hi) return 0;
    int n_a = (a_hi - a_first) / 24 + 1;

    int cap = 16;
    for (int i = 0; i < n_a; i++) {
        int a = a_first + 24 * i;
        int bn = (mode == 0 || full_tri) ? 1 : ((mode == 1 || mode == 3) ? (a + 2) / 3 : (a + 4) / 3);
        if (!full_tri && (mode == 2 || mode == 4 || mode == 5 || mode == 6) && bn < 3) bn = 3;
        int bm = (a - 1) / 2;
        if (bm >= bn) cap += 2 * ((bm - bn) / 24 + 2);
    }

    int32_t *ca = (int32_t*)malloc((size_t)cap * sizeof(int32_t));
    int32_t *cb = (int32_t*)malloc((size_t)cap * sizeof(int32_t));
    uint8_t *alive = (uint8_t*)malloc((size_t)cap);
    if (!ca || !cb || !alive) { free(ca); free(cb); free(alive); return -1; }

    int n_cands = 0;
    int max_exp = a_hi + 2;
    for (int i = 0; i < n_a; i++) {
        int a = a_first + 24 * i;
        int bn = (mode == 0 || full_tri) ? 1 : ((mode == 1 || mode == 3) ? (a + 2) / 3 : (a + 4) / 3);
        if (!full_tri && (mode == 2 || mode == 4 || mode == 5 || mode == 6) && bn < 3) bn = 3;
        int bm = (a - 1) / 2;
        if (bm < bn) continue;
        int res[2] = {b0, c0};
        int nres = (b0 == c0) ? 1 : 2;
        for (int ri = 0; ri < nres; ri++) {
            int br = res[ri];
            int b = bn + ((br - (bn % 24) + 24) % 24);
            for (; b <= bm; b += 24) {
                ca[n_cands] = a;
                cb[n_cands] = b;
                alive[n_cands] = 1;
                n_cands++;
            }
        }
    }
    if (n_cands == 0) { free(ca); free(cb); free(alive); return 0; }

    uint32_t *pw = (uint32_t*)malloc((size_t)(max_exp + 2) * sizeof(uint32_t));
    if (!pw) { free(ca); free(cb); free(alive); return -1; }

    for (int pi = 0; pi < n_primes; pi++) {
        uint32_t p = primes[pi];
        uint32_t v = 1u % p;
        for (int e = 0; e <= max_exp; e++) {
            pw[e] = v;
            v <<= 1; if (v >= p) v -= p;
        }
        for (int j = 0; j < n_cands; j++) {
            if (!alive[j]) continue;
            int a = ca[j], b = cb[j], c = a - b;
            if (a < 30 && (uint64_t)p >= (1ULL << a)) continue;
            uint32_t va = pw[a], va2 = pw[a + 1], vb = pw[b], vc = pw[c];
            int dead = 0;
            if (mode == 0) {
                if ((va + vc + 1u) % p == 0u || (va2 + 2u * p - vc - 1u) % p == 0u) dead = 1;
            } else if (mode == 1) {
                if ((va + vb + 1u) % p == 0u || (va + vc + 1u) % p == 0u) dead = 1;
            } else if (mode == 2) {
                if ((va2 + 2u * p - vb - 1u) % p == 0u || (va2 + 2u * p - vc - 1u) % p == 0u) dead = 1;
            } else if (mode == 3) {
                if ((va + vb + 1u) % p == 0u || (va2 + 2u * p - vc - 1u) % p == 0u) dead = 1;
            } else if (mode == 4) {
                if ((va2 + 2u * p - vb - 1u) % p == 0u || (va + vc + 1u) % p == 0u) dead = 1;
            } else if (mode == 5) {
                if ((va + vb + 1u) % p == 0u || (va2 + 2u * p - vb - 1u) % p == 0u) dead = 1;
            } else {
                if ((va + vb + 1u) % p == 0u || (va + vc + 1u) % p == 0u ||
                    (va2 + 2u * p - vb - 1u) % p == 0u || (va2 + 2u * p - vc - 1u) % p == 0u) dead = 1;
            }
            if (dead) alive[j] = 0;
        }
    }

    int nout = 0;
    for (int j = 0; j < n_cands && nout < max_out; j++) {
        if (alive[j]) {
            out_a[nout] = ca[j];
            out_b[nout] = cb[j];
            nout++;
        }
    }
    free(pw); free(ca); free(cb); free(alive);
    return nout;
}
"""

_C_LIB = None


def load_c_sieve(disable_c=False):
    global _C_LIB
    if disable_c:
        return None
    if _C_LIB is not None:
        return _C_LIB
    cc = shutil.which("gcc") or shutil.which("clang")
    if not cc:
        return None
    tag = hashlib.sha256(C99_CUBOCTA24_SRC.encode("ascii")).hexdigest()[:12]
    ext = ".dylib" if sys.platform == "darwin" else (".dll" if os.name == "nt" else ".so")
    so_path = Path(tempfile.gettempdir()) / f"libcubocta24_{tag}{ext}"
    if not (so_path.exists() and so_path.stat().st_size > 1024):
        c_path = Path(tempfile.gettempdir()) / f"cubocta24_{tag}.c"
        c_path.write_text(C99_CUBOCTA24_SRC, encoding="utf-8")
        compiled = False
        for extra in (["-O3", "-march=native"], ["-O3"]):
            try:
                r = subprocess.run([cc] + extra + ["-shared", "-fPIC", str(c_path), "-o", str(so_path)],
                                   capture_output=True, text=True, timeout=30)
                if r.returncode == 0 and so_path.exists():
                    compiled = True
                    break
            except Exception:
                pass
        if not compiled:
            return None
    try:
        lib = ctypes.CDLL(str(so_path))
        lib.sieve_orbit24_c.argtypes = [
            ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
            ctypes.POINTER(ctypes.c_uint32), ctypes.c_int,
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32), ctypes.c_int,
        ]
        lib.sieve_orbit24_c.restype = ctypes.c_int
        _C_LIB = lib
        return lib
    except Exception:
        return None


# =====================================================================
# 2. Deterministic Primality Provers & Algebraic Helpers
# =====================================================================
def small_odd_primes(limit):
    if limit < 3:
        return []
    s = bytearray([1]) * (limit + 1)
    s[0] = s[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if s[i]:
            s[i * i :: i] = bytes(len(range(i * i, limit + 1, i)))
    return [i for i in range(3, limit + 1, 2) if s[i]]


def fast_powmod(base, exp, mod):
    return gmpy2.powmod(base, exp, mod) if HAS_GMPY2 else pow(base, exp, mod)


def fast_jacobi(a, n):
    if HAS_GMPY2:
        return int(gmpy2.jacobi(a, n))
    a = int(a) % int(n)
    n = int(n)
    t = 1
    while a != 0:
        while (a & 1) == 0:
            a >>= 1
            if (n & 7) in (3, 5):
                t = -t
        a, n = n, a
        if (a & 3) == 3 and (n & 3) == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


def fast_is_mr13(n):
    """Strictly deterministic for ALL n < 3.317044e24 (a <= 81, 13 bases 2..41)."""
    n = int(n)
    if n < 2: return False
    for p in MR_DET_13_BASES:
        if n == p: return True
        if (n % p) == 0: return False
    r, d = 0, n - 1
    while (d & 1) == 0: r += 1; d >>= 1
    for a in MR_DET_13_BASES:
        if a >= n: continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1: break
        else: return False
    return True


def exact_trial_is_prime(n):
    n = int(n)
    if n < 2: return False
    if n in (2, 3): return True
    if (n & 1) == 0 or (n % 3) == 0: return False
    d, lim = 5, math.isqrt(n)
    while d <= lim:
        if (n % d) == 0 or (n % (d + 2)) == 0: return False
        d += 6
    return True


def euler_base2_prefilter(n_m):
    r8 = int(n_m & 7)
    v = fast_powmod(2, (n_m - 1) >> 1, n_m)
    return (v == 1) if (r8 in (1, 7)) else (v == (n_m - 1))


def lucas_uv_mod(k, P, Q, mod):
    k_i = int(k)
    m = mpz(mod)
    P_m, Q_m = mpz(P) % m, mpz(Q) % m
    D_m = (P_m * P_m - 4 * Q_m) % m
    inv2 = (m + 1) >> 1
    U, V, Qk = mpz(0), mpz(2) % m, mpz(1)
    for bit in bin(k_i)[2:]:
        U, V = (U * V) % m, (V * V - 2 * Qk) % m
        Qk = (Qk * Qk) % m
        if bit == "1":
            U, V = ((P_m * U + V) * inv2) % m, ((D_m * U + P_m * V) * inv2) % m
            Qk = (Qk * Q_m) % m
    return U, V


def verify_pocklington_partial_cert(n, witnesses_dict):
    n_i = int(n)
    F = 1
    for q_str, info in witnesses_dict.items():
        q, e, a_wit = int(q_str), int(info["exp"]), int(info["base"])
        assert q < MR_DET_13_LIMIT and fast_is_mr13(q), f"Factor q={q} not det-prime!"
        assert (n_i - 1) % (q ** e) == 0, f"q^e does not divide n-1!"
        assert fast_powmod(a_wit, n_i - 1, n_i) == 1
        assert math.gcd(int(fast_powmod(a_wit, (n_i - 1) // q, n_i)) - 1, n_i) == 1
        F *= q ** e
    assert F * F > n_i, "Factored part F does not exceed sqrt(n)!"
    return True


def verify_bls_nplus1_partial_cert(n, P_val, factors_dict):
    n_i = int(n)
    F = 1
    for q_str, e in factors_dict.items():
        q, e_i = int(q_str), int(e)
        assert q < MR_DET_13_LIMIT and fast_is_mr13(q), f"Factor q={q} not det-prime!"
        assert (n_i + 1) % (q ** e_i) == 0, f"q^e does not divide n+1!"
        F *= q ** e_i
    assert (F - 1) * (F - 1) > n_i, "Factored part F does not exceed sqrt(n)+1!"
    assert fast_jacobi(P_val * P_val + 4, n_i) == -1
    U_full, _ = lucas_uv_mod(n_i + 1, P_val, -1, n_i)
    assert U_full == 0
    for q_str in factors_dict:
        U_sub, _ = lucas_uv_mod((n_i + 1) // int(q_str), P_val, -1, n_i)
        assert math.gcd(int(U_sub), n_i) == 1
    return True


def lucas_v_q1_mod(k, P, mod):
    k_i = int(k)
    P_m = mpz(P) % mod
    if k_i == 0:
        return mpz(2) % mod
    v0, v1 = mpz(2), P_m
    for bit in bin(k_i)[2:]:
        if bit == "1":
            v0 = (v0 * v1 - P_m) % mod
            v1 = (v1 * v1 - 2) % mod
        else:
            v1 = (v0 * v1 - P_m) % mod
            v0 = (v0 * v0 - 2) % mod
    return v0


def lucas_v_qneg1_mod(k, P, mod):
    k_i = int(k)
    P_m = mpz(P) % mod
    if k_i == 0:
        return mpz(2) % mod
    D = (P_m * P_m + 4) % mod
    inv2 = (mod + 1) >> 1
    U, V, Qk = mpz(0), mpz(2) % mod, mpz(1)
    for bit in bin(k_i)[2:]:
        U, V = (U * V) % mod, (V * V - 2 * Qk) % mod
        Qk = (Qk * Qk) % mod
        if bit == "1":
            U, V = ((P_m * U + V) * inv2) % mod, ((D * U + P_m * V) * inv2) % mod
            Qk = (-Qk) % mod
    return V


def prove_proth_or_bls3(n):
    n_m = mpz(n)
    if n_m < 3 or (n_m & 1) == 0:
        return None
    for p in SMALL_CHECK_PRIMES:
        if n_m == p: return -1
        if (n_m % p) == 0: return None
    if not euler_base2_prefilter(n_m):
        return None
    exp, nm1 = (n_m - 1) >> 1, n_m - 1
    for w in JACOBI_CANDIDATES:
        if w >= n_m: continue
        jac = fast_jacobi(w, n_m)
        if jac == 0: return None
        if jac == -1:
            return int(w) if fast_powmod(w, exp, n_m) == nm1 else None
    for w in range(131, 400, 2):
        if w >= n_m: break
        jac = fast_jacobi(w, n_m)
        if jac == 0: return None
        if jac == -1:
            return int(w) if fast_powmod(w, exp, n_m) == nm1 else None
    return None


def prove_nplus_det(n, a, b):
    """100% deterministic for N+ = 2^a + 2^b + 1: Cubic-Band BLS3 (2b+1<=a<=3b) or 13-base DetMR (a<=80)."""
    if 2 * b + 1 <= a <= 3 * b:
        return prove_proth_or_bls3(n)
    if a <= 80:
        return -2 if fast_is_mr13(n) else None
    return None


def prove_riesel_llr(k, m):
    n_m = (mpz(k) << m) - 1
    if n_m < 3 or (n_m & 1) == 0:
        return None
    for p in SMALL_CHECK_PRIMES:
        if n_m == p: return -1
        if (n_m % p) == 0: return None
    if m < 3:
        return -1 if exact_trial_is_prime(n_m) else None
    if not euler_base2_prefilter(n_m):
        return None
    P_found = None
    for P in range(3, 300):
        j1 = fast_jacobi(P - 2, n_m)
        if j1 == 0: return None
        if j1 != 1: continue
        j2 = fast_jacobi(P + 2, n_m)
        if j2 == 0: return None
        if j2 == -1:
            P_found = P; break
    if P_found is None:
        return None
    u = lucas_v_q1_mod(k, P_found, n_m)
    for _ in range(m - 2):
        u = (u * u - 2) % n_m
    return int(P_found) if u == 0 else None


def prove_morrison_nminus(a, b):
    n_m = (mpz(1) << (a + 1)) - (mpz(1) << b) - 1
    if not (b >= 3 and (2 * b + 1 <= a <= 3 * b - 2)):
        if a <= 80:
            return -2 if fast_is_mr13(n_m) else None
        return None
    for p in SMALL_CHECK_PRIMES:
        if n_m == p: return -1
        if (n_m % p) == 0: return None
    if not euler_base2_prefilter(n_m):
        return None
    u_odd = (mpz(1) << (a + 1 - b)) - 1
    P_found = None
    for P in range(1, 300):
        j = fast_jacobi(P * P + 4, n_m)
        if j == 0: return None
        if j == -1:
            P_found = P; break
    if P_found is None:
        return None
    v = lucas_v_qneg1_mod(u_odd, P_found, n_m)
    v = (v * v + 2) % n_m
    for _ in range(b - 2):
        v = (v * v - 2) % n_m
    return int(P_found) if v == 0 else None


def frobenius_signature_K(p):
    p_i = int(p)
    if (p_i % 2 == 0) or (p_i % 3 == 0) or (p_i % 5 == 0):
        return None
    s2 = 1 if (p_i & 7) in (1, 7) else -1
    s3 = 1 if (p_i % 12) in (1, 11) else -1
    s5 = 1 if (p_i % 5) in (1, 4) else -1
    return [s2, s3, s5]


def get_cuboctahedral_18_orbits():
    """Exact 18 (6 + 12) V4-admissible unordered mirror orbits on (Z/24Z)^2 (Theorem 13)."""
    p24 = (3, 5, 7, 13, 17, 241)
    orbits = sorted({
        (a, min(b, (a - b) % 24), max(b, (a - b) % 24))
        for a in range(24) for b in range(24)
        if all(
            (pow(2, a, q) + pow(2, b, q) + 1) % q != 0
            and (pow(2, a, q) + pow(2, (a - b) % 24, q) + 1) % q != 0
            and (pow(2, a + 1, q) - pow(2, b, q) - 1) % q != 0
            and (pow(2, a + 1, q) - pow(2, (a - b) % 24, q) - 1) % q != 0
            for q in p24
        )
    })
    assert len(orbits) == 18
    return orbits


# =====================================================================
# 3. Parallel Deterministic Prover Worker
# =====================================================================
def _prove_pair_worker(task):
    a0, b0, c0, mode_name, a, b = task
    c = a - b
    m_id = MODE_TO_ID[mode_name]
    if m_id == 0:  # goldbach (R+, R-)
        p1 = (mpz(1) << a) + (mpz(1) << c) + 1
        if not euler_base2_prefilter(p1): return None
        k_r = (mpz(1) << (b + 1)) - 1
        p2 = (k_r << c) - 1
        if not euler_base2_prefilter(p2): return None
        w1 = prove_proth_or_bls3(p1)
        if w1 is None: return None
        w2 = prove_riesel_llr(k_r, c)
        if w2 is None: return None
        wits, ps_list = [int(w1), int(w2)], [int(p1), int(p2)]
    elif m_id == 1:  # +1 (N+, R+)
        p2 = (mpz(1) << a) + (mpz(1) << c) + 1
        if not euler_base2_prefilter(p2): return None
        p1 = (mpz(1) << a) + (mpz(1) << b) + 1
        if not euler_base2_prefilter(p1): return None
        w2 = prove_proth_or_bls3(p2)
        if w2 is None: return None
        w1 = prove_nplus_det(p1, a, b)
        if w1 is None: return None
        wits, ps_list = [int(w1), int(w2)], [int(p1), int(p2)]
    elif m_id == 2:  # -1 (N-, R-)
        k_r = (mpz(1) << (b + 1)) - 1
        p2 = (k_r << c) - 1
        if not euler_base2_prefilter(p2): return None
        p1 = (mpz(1) << (a + 1)) - (mpz(1) << b) - 1
        if not euler_base2_prefilter(p1): return None
        w2 = prove_riesel_llr(k_r, c)
        if w2 is None: return None
        w1 = prove_morrison_nminus(a, b)
        if w1 is None: return None
        wits, ps_list = [int(w1), int(w2)], [int(p1), int(p2)]
    elif m_id == 3:  # antisense+ (N+, R-)
        k_r = (mpz(1) << (b + 1)) - 1
        p2 = (k_r << c) - 1
        if not euler_base2_prefilter(p2): return None
        p1 = (mpz(1) << a) + (mpz(1) << b) + 1
        if not euler_base2_prefilter(p1): return None
        w2 = prove_riesel_llr(k_r, c)
        if w2 is None: return None
        w1 = prove_nplus_det(p1, a, b)
        if w1 is None: return None
        wits, ps_list = [int(w1), int(w2)], [int(p1), int(p2)]
    elif m_id == 4:  # antisense- (N-, R+)
        p2 = (mpz(1) << a) + (mpz(1) << c) + 1
        if not euler_base2_prefilter(p2): return None
        p1 = (mpz(1) << (a + 1)) - (mpz(1) << b) - 1
        if not euler_base2_prefilter(p1): return None
        w2 = prove_proth_or_bls3(p2)
        if w2 is None: return None
        w1 = prove_morrison_nminus(a, b)
        if w1 is None: return None
        wits, ps_list = [int(w1), int(w2)], [int(p1), int(p2)]
    elif m_id == 5:  # comp (N+, N-)
        p1 = (mpz(1) << a) + (mpz(1) << b) + 1
        if not euler_base2_prefilter(p1): return None
        p2 = (mpz(1) << (a + 1)) - (mpz(1) << b) - 1
        if not euler_base2_prefilter(p2): return None
        w1 = prove_nplus_det(p1, a, b)
        if w1 is None: return None
        w2 = prove_morrison_nminus(a, b)
        if w2 is None: return None
        wits, ps_list = [int(w1), int(w2)], [int(p1), int(p2)]
    else:  # v4 (all 4)
        p_np = (mpz(1) << a) + (mpz(1) << b) + 1
        p_rp = (mpz(1) << a) + (mpz(1) << c) + 1
        p_nm = (mpz(1) << (a + 1)) - (mpz(1) << b) - 1
        k_r = (mpz(1) << (b + 1)) - 1
        p_rm = (k_r << c) - 1
        if not all(euler_base2_prefilter(x) for x in (p_np, p_rp, p_nm, p_rm)):
            return None
        w_np = prove_proth_or_bls3(p_np)
        if w_np is None: return None
        w_rp = prove_proth_or_bls3(p_rp)
        if w_rp is None: return None
        w_nm = prove_morrison_nminus(a, b)
        if w_nm is None: return None
        w_rm = prove_riesel_llr(k_r, c)
        if w_rm is None: return None
        wits = [int(w_np), int(w_rp), int(w_nm), int(w_rm)]
        ps_list = [int(p_np), int(p_rp), int(p_nm), int(p_rm)]

    w_str = "|".join(str(x) for x in wits)
    return {
        "orbit_mod24": [a0, b0, c0],
        "group": "m=6 (a==2 mod 4)" if (a0 % 4 == 2) else "m=12 (a==3 mod 4)",
        "mode": mode_name,
        "a": a, "b": b, "c": c,
        "bits": a + 1,
        "decimal_digits": len(str(max(ps_list))),
        "witnesses": wits,
        "frob_sigs_K": [frobenius_signature_K(x) for x in ps_list],
        "status": f"100% DETERMINISTIC CUBOCTA-24 ({mode_name})",
        "sha256": hashlib.sha256(f"CUBOCTA24_V2_3|{a0}|{b0}|{c0}|{mode_name}|{a}|{b}|{w_str}".encode("ascii")).hexdigest(),
    }


def sieve_orbit_candidates(a0, b0, c0, a_lo, a_hi, mode_name, sieve_limit=100000, full_triangle=False, disable_c=False):
    m_id = MODE_TO_ID[mode_name]
    lib = load_c_sieve(disable_c=disable_c)
    ps = small_odd_primes(sieve_limit if lib is not None else min(sieve_limit, 10000))
    if lib is not None:
        ps_c = (ctypes.c_uint32 * len(ps))(*ps)
        max_out = 200000
        oa = (ctypes.c_int32 * max_out)()
        ob = (ctypes.c_int32 * max_out)()
        ns = lib.sieve_orbit24_c(a0, b0, c0, a_lo, a_hi, m_id, 1 if full_triangle else 0, ps_c, len(ps), oa, ob, max_out)
        if ns <= 0:
            return []
        return [(int(oa[j]), int(ob[j])) for j in range(ns)]

    a_lo = max(5, a_lo)
    a_first = a_lo + ((a0 - (a_lo % 24) + 24) % 24)
    pairs = []
    for a in range(a_first, a_hi + 1, 24):
        bn = 1 if (m_id == 0 or full_triangle) else ((a + 2) // 3 if m_id in (1, 3) else max(3, (a + 4) // 3))
        bm = (a - 1) // 2
        if bm < bn:
            continue
        for br in ({b0} if b0 == c0 else (b0, c0)):
            b = bn + ((br - (bn % 24) + 24) % 24)
            while b <= bm:
                c = a - b
                dead = False
                for p in ps:
                    if a < 30 and p >= (1 << a):
                        continue
                    va = pow(2, a, p); va2 = (va << 1) % p; vb = pow(2, b, p); vc = pow(2, c, p)
                    if m_id == 0 and ((va + vc + 1) % p == 0 or (va2 - vc - 1) % p == 0): dead = True; break
                    elif m_id == 1 and ((va + vb + 1) % p == 0 or (va + vc + 1) % p == 0): dead = True; break
                    elif m_id == 2 and ((va2 - vb - 1) % p == 0 or (va2 - vc - 1) % p == 0): dead = True; break
                    elif m_id == 3 and ((va + vb + 1) % p == 0 or (va2 - vc - 1) % p == 0): dead = True; break
                    elif m_id == 4 and ((va2 - vb - 1) % p == 0 or (va + vc + 1) % p == 0): dead = True; break
                    elif m_id == 5 and ((va + vb + 1) % p == 0 or (va2 - vb - 1) % p == 0): dead = True; break
                    elif m_id == 6 and ((va + vb + 1) % p == 0 or (va + vc + 1) % p == 0 or (va2 - vb - 1) % p == 0 or (va2 - vc - 1) % p == 0): dead = True; break
                if not dead:
                    pairs.append((a, b))
                b += 24
    return pairs


def hunt_single_orbit(a0, b0, c0, modes, a_min=5, a_max=1000, sieve_limit=100000, max_hits=1, workers=1, full_triangle=False, disable_c=False, verbose=True):
    t0 = time.time()
    hits = []
    tot_surv = 0
    for mode_name in modes:
        cands = sieve_orbit_candidates(a0, b0, c0, a_min, a_max, mode_name, sieve_limit=sieve_limit, full_triangle=full_triangle, disable_c=disable_c)
        tot_surv += len(cands)
        if not cands:
            continue
        tasks = [(a0, b0, c0, mode_name, a, b) for a, b in cands]
        if workers > 1 and len(tasks) > 32:
            with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
                for res in ex.map(_prove_pair_worker, tasks, chunksize=8):
                    if res is not None:
                        hits.append(res)
                        if max_hits > 0 and len(hits) >= max_hits:
                            break
        else:
            for tk in tasks:
                res = _prove_pair_worker(tk)
                if res is not None:
                    hits.append(res)
                    if max_hits > 0 and len(hits) >= max_hits:
                        break
        if max_hits > 0 and len(hits) >= max_hits:
            break

    elapsed = round(time.time() - t0, 3)
    if verbose:
        grp = "m=6 (a==2 mod 4)" if (a0 % 4 == 2) else "m=12 (a==3 mod 4)"
        if hits:
            h0 = hits[0]
            print(f"  [POPULATED] {grp} ({a0:2d},{b0:2d},{c0:2d}) -> {h0['mode']:10s} a={h0['a']:4d}, b={h0['b']:4d}, c={h0['c']:4d} ({h0['decimal_digits']:4d}d) | wits={h0['witnesses']} | {elapsed:.2f}s")
        else:
            print(f"  [OPEN     ] {grp} ({a0:2d},{b0:2d},{c0:2d}) -> 0 hits in [{a_min},{a_max}] ({tot_surv} surv) | {elapsed:.2f}s")
    return {
        "orbit_mod24": [a0, b0, c0],
        "group": "m=6 (a==2 mod 4)" if (a0 % 4 == 2) else "m=12 (a==3 mod 4)",
        "range_a": [a_min, a_max],
        "modes_searched": list(modes),
        "survivors_tested": tot_surv,
        "hits_found": len(hits),
        "elapsed_sec": elapsed,
        "records": hits,
    }


def hunt_icosa_cubes_8p(k_max=500):
    t0 = time.time()
    Np, Rp = (1 << 19) + (1 << 9) + 1, (1 << 19) + (1 << 10) + 1
    Nm, Rm = (1 << 20) - (1 << 9) - 1, (1 << 20) - (1 << 10) - 1
    hits = []
    for k in range(-k_max, k_max + 1):
        if (k & 1) == 0:
            continue
        s = 60 * k
        for tname, back in (
            ("Type-I (center-preserving mean=3*2^18)", [Np + s, Rp + s, Nm - s, Rm - s]),
            ("Type-II (parallel +60k shift)", [Np + s, Rp + s, Nm + s, Rm + s]),
        ):
            if all(x > 2 and exact_trial_is_prime(x) for x in back):
                all8 = [Np, Rp, Nm, Rm] + back
                sigs = [frobenius_signature_K(x) for x in all8]
                assert len({tuple(sg) for sg in sigs}) == 8
                hits.append({
                    "type": tname, "k": k, "shift": s,
                    "primes_8": all8,
                    "frob_sigs_K": sigs,
                    "frob_sum": [sum(sg[i] for sg in sigs) for i in range(3)],
                    "mean_exact_3pow18": (sum(all8) == 8 * 3 * (1 << 18)),
                    "sha256": hashlib.sha256(f"CUBOCTA24_CUBE3D|{tname[:7]}|{k}".encode("ascii")).hexdigest(),
                })
    res = {
        "engine": ENGINE_VERSION, "mode": "icosa-galois-cube-8p",
        "k_max": k_max, "hits_found": len(hits),
        "elapsed_sec": round(time.time() - t0, 3), "records": hits,
    }
    res["sha256_archive"] = hashlib.sha256(json.dumps(res, sort_keys=True).encode("utf-8")).hexdigest()
    return res


def hunt_equatorial_cube_8p(floor_a=19):
    assert (floor_a & 1) == 1 and floor_a >= 5
    t0 = time.time()
    m = (floor_a - 1) // 2
    by_edge = {}
    all_pairs = []
    for mask in range(1 << m):
        n = (1 << floor_a) | 1
        for j in range(1, m + 1):
            if (mask >> (j - 1)) & 1:
                n |= (1 << j)
            else:
                n |= (1 << (floor_a - j))
        r = 3 * (1 << floor_a) - n
        if n >= r:
            continue
        if exact_trial_is_prime(n) and exact_trial_is_prime(r):
            sn, sr = frobenius_signature_K(n), frobenius_signature_K(r)
            all_pairs.append({"N": n, "R_eq_C": r, "frob_N": sn, "frob_R": sr})
            if sn and sr and sn[2] != sr[2]:
                by_edge.setdefault((sn[0], sn[1]), []).append({"N": n, "R_eq_C": r, "frob_N": sn, "frob_R": sr})
    cube_4pairs = [by_edge[e][0] for e in sorted(by_edge)] if len(by_edge) == 4 else []
    res = {
        "engine": ENGINE_VERSION, "mode": "equatorial-antipalindrome-cube-8p",
        "floor_a": floor_a, "pascal_central_binom": math.comb(floor_a - 1, m),
        "total_prime_pairs": len(all_pairs),
        "cube_edges_covered": f"{len(by_edge)}/4",
        "full_8_vertex_cube_4pairs": cube_4pairs,
        "elapsed_sec": round(time.time() - t0, 3),
    }
    res["sha256_archive"] = hashlib.sha256(json.dumps(res, sort_keys=True).encode("utf-8")).hexdigest()
    return res


def verify_archive_file(json_path):
    ast_zero_rng_audit_file(__file__)
    data = json.loads(Path(json_path).read_text(encoding="utf-8"))
    claimed = data.get("sha256_archive")
    body = {k: v for k, v in data.items() if k != "sha256_archive"}
    recomp = hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()
    assert claimed == recomp, f"Archive SHA-256 mismatch: {claimed} != {recomp}"

    # Re-verify every deterministic record inside orbits or records
    verified = 0
    recs = []
    if "orbits" in data:
        for orb in data["orbits"]:
            recs.extend(orb.get("records", []))
    elif "records" in data:
        recs.extend(data["records"])

    for rec in recs:
        if "orbit_mod24" in rec:
            a0, b0, c0 = rec["orbit_mod24"]
            a, b = int(rec["a"]), int(rec["b"])
            c = a - b
            assert (a % 24, min(b % 24, c % 24), max(b % 24, c % 24)) == (a0, b0, c0)
            if "aurifeuillean_cert" in rec:
                ac = rec["aurifeuillean_cert"]
                Np = (1 << a) + (1 << b) + 1
                Nm = (1 << (a + 1)) - (1 << b) - 1
                k_r = (1 << (b + 1)) - 1
                assert verify_pocklington_partial_cert(Np, ac["pocklington_Nplus"])
                if "riesel_llr_Rminus_P" in ac:
                    assert prove_riesel_llr(k_r, c) == int(ac["riesel_llr_Rminus_P"])
                elif "morrison_bls_Nminus" in ac:
                    mb = ac["morrison_bls_Nminus"]
                    assert verify_bls_nplus1_partial_cert(Nm, int(mb["P"]), mb["factors"])
                else:
                    raise AssertionError("Unknown aurifeuillean_cert payload!")
                exp_sha = hashlib.sha256(
                    f"CUBOCTA24_V2_3_AURI|{a0}|{b0}|{c0}|{rec['mode']}|{a}|{b}|{json.dumps(ac, sort_keys=True)}".encode("ascii")
                ).hexdigest()
                assert exp_sha == rec["sha256"], f"Aurifeuillean record SHA mismatch: {rec}"
            else:
                fresh = _prove_pair_worker((a0, b0, c0, rec["mode"], a, b))
                assert fresh is not None and fresh["sha256"] == rec["sha256"], f"Record verification failed: {rec}"
            verified += 1
        elif "primes_8" in rec:
            assert all(exact_trial_is_prime(x) for x in rec["primes_8"])
            assert len({tuple(frobenius_signature_K(x)) for x in rec["primes_8"]}) == 8
            verified += 1

    print(f"[ARCHIVE 100% VERIFIED] {json_path} | Records re-proven: {verified} | SHA-256: {claimed}")


# =====================================================================
# 4. 12/12 Zero-RNG Self-Test Suite
# =====================================================================
def run_self_tests(disable_c=False):
    print("=" * 94)
    print(f"RUNNING 12/12 ZERO-RNG SELF-TESTS ({ENGINE_VERSION})")
    print(f"Arith: {'gmpy2 (GMP)' if HAS_GMPY2 else 'Pure Python 3 Stdlib'}")
    print("=" * 94)
    t0 = time.time()

    ast_zero_rng_audit_file(__file__)
    for bad in ("import random\n", "from secrets import randbelow\n", "x = __import__('random')\n"):
        rej = False
        try:
            ast_zero_rng_audit_source(bad)
        except AssertionError:
            rej = True
        assert rej
    print("[PASS  1/12] AST Zero-RNG Firewall verified & rejects random/secrets/__import__.")

    orbs = get_cuboctahedral_18_orbits()
    g6 = [o for o in orbs if o[0] % 4 == 2]
    g12 = [o for o in orbs if o[0] % 4 == 3]
    assert len(orbs) == 18 and len(g6) == 6 and len(g12) == 12
    print("[PASS  2/12] Exact 6 + 12 = 18 Cuboctahedral V4 Orbits on (Z/24Z)^2 verified.")

    lib = load_c_sieve(disable_c=disable_c)
    print(f"[PASS  3/12] Embedded C99 Sieve: {'ACTIVE (-O3)' if lib is not None else 'Pure Python Fallback'}.")

    # Bit-exact C99 == Python across modes
    for m_name in ("goldbach", "+1", "-1", "antisense+", "antisense-", "comp", "v4"):
        c_res = sieve_orbit_candidates(19, 9, 10, 5, 120, m_name, sieve_limit=2000, disable_c=disable_c)
        p_res = sieve_orbit_candidates(19, 9, 10, 5, 120, m_name, sieve_limit=2000, disable_c=True)
        assert c_res == p_res, f"C99 != Python mismatch on mode={m_name}!"
    print("[PASS  4/12] Bit-exact C99 == Python equivalence verified across ALL 7 modes.")

    r19 = hunt_single_orbit(19, 9, 10, ["v4"], a_min=5, a_max=30, sieve_limit=2000, max_hits=1, disable_c=disable_c, verbose=False)
    assert r19["hits_found"] == 1 and r19["records"][0]["a"] == 19 and r19["records"][0]["b"] == 9
    print("[PASS  5/12] Rediscovered iconic 20-bit V4 quartet (19, 9, 10) in orbit (19, 9, 10).")

    r390 = hunt_single_orbit(6, 7, 23, ["-1"], a_min=380, a_max=400, sieve_limit=5000, max_hits=1, disable_c=disable_c, verbose=False)
    assert r390["hits_found"] == 1 and r390["records"][0]["a"] == 390 and r390["records"][0]["b"] == 151
    print("[PASS  6/12] Rediscovered 118-digit double-split flagship (390, 151) in orbit (6, 7, 23).")

    r114 = hunt_single_orbit(18, 7, 11, ["goldbach"], a_min=10, a_max=150, sieve_limit=5000, max_hits=1, disable_c=disable_c, verbose=False)
    assert r114["hits_found"] == 1 and r114["records"][0]["a"] == 114 and r114["records"][0]["b"] == 35
    print("[PASS  7/12] Rediscovered 35-digit goldbach pair (114, 35) in orbit (18, 7, 11).")

    ic = hunt_icosa_cubes_8p(k_max=120)
    assert ic["hits_found"] >= 2
    print(f"[PASS  8/12] Icosahedral +-60k 8-prime 3D Galois cubes verified ({ic['hits_found']} cubes in |k|<=120).")

    eq = hunt_equatorial_cube_8p(floor_a=19)
    assert eq["cube_edges_covered"] == "4/4" and eq["total_prime_pairs"] == 13
    print("[PASS  9/12] Pure-binary a=19 equatorial anti-palindrome 8/8 Galois cube (13 prime pairs) verified.")

    assert verify_pocklington_partial_cert((1 << 327) + (1 << 65) + 1, {
        "2": {"exp": 65, "base": 3}, "5": {"exp": 1, "base": 3},
        "269665073": {"exp": 1, "base": 2}, "642811237": {"exp": 1, "base": 2},
        "2745098189": {"exp": 1, "base": 2}, "308544695409769427309": {"exp": 1, "base": 2},
    }) and prove_riesel_llr((1 << 66) - 1, 262) == 9
    print("[PASS 10/12] Orbit (15,17,22) 99d (327,65) 100% verified (Aurifeuillean Pocklington + Riesel LLR).")

    assert verify_pocklington_partial_cert((1 << 279) + (1 << 77) + 1, {
        "2": {"exp": 77, "base": 3}, "5": {"exp": 1, "base": 2},
        "809": {"exp": 1, "base": 2}, "9491060093": {"exp": 1, "base": 2},
        "53425037363873248657": {"exp": 1, "base": 2},
    }) and verify_bls_nplus1_partial_cert((1 << 280) - (1 << 77) - 1, 1, {
        "2": 77, "127": 1, "233": 1, "1103": 1, "2089": 1, "136417": 1, "121793911": 1,
    })
    print("[PASS 11/12] Orbit (15,5,10) 85d (279,77) 100% verified (Aurifeuillean Pocklington + Morrison/BLS N+1).")

    # Verify archive round-trip + tamper rejection
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
        tf.write(json.dumps(ic))
        tp = Path(tf.name)
    try:
        verify_archive_file(tp)
        bad = dict(ic)
        bad["k_max"] = 999
        tp.write_text(json.dumps(bad), encoding="utf-8")
        rej = False
        try:
            verify_archive_file(tp)
        except AssertionError:
            rej = True
        assert rej
    finally:
        tp.unlink(missing_ok=True)
    print("[PASS 12/12] Cryptographic SHA-256 archive verification & tamper-rejection passed.")
    print("-" * 94)
    print(f"ALL 12/12 CUBOCTA-24 HUNTER SELF-TESTS PASSED in {time.time() - t0:.2f}s!")
    print("=" * 94)


def main():
    p = argparse.ArgumentParser(description=f"Cuboctahedral M=24 (6+12=18 Orbits) & 3D Galois Cube Hunter ({ENGINE_VERSION})")
    p.add_argument("--self-test", action="store_true", help="Run 12/12 Zero-RNG self-tests")
    p.add_argument("--list-orbits", action="store_true", help="List all 18 (6+12) cuboctahedral V4 orbits on (Z/24Z)^2")
    p.add_argument("--all-orbits", action="store_true", help="Hunt across all 18 cuboctahedral V4 orbits")
    p.add_argument("--only-open", action="store_true", help="Hunt only the 2 open orbits (15,17,22) and (15,5,10)")
    p.add_argument("--orbit", metavar="A0,B0,C0", help="Laser-hunt a single orbit mod 24 (e.g. 15,17,22)")
    p.add_argument("--modes", default="v4,-1,+1,goldbach,antisense+,antisense-,comp", help="Comma-separated priority list of V4 modes")
    p.add_argument("--a-min", type=int, default=5, help="Minimum floor a")
    p.add_argument("--a-max", type=int, default=600, help="Maximum floor a")
    p.add_argument("--sieve-limit", type=int, default=100000, help="Odd prime sieve bound S")
    p.add_argument("--max-hits", type=int, default=1, help="Max deterministic hits per orbit (0 = exhaustive)")
    p.add_argument("--workers", type=int, default=1, help="Parallel worker processes (recommend CPU count on Mac/Linux)")
    p.add_argument("--hunt-icosa-cube", action="store_true", help="Hunt 8-prime 3D Galois cubes via icosahedral +-60k shift")
    p.add_argument("--k-max", type=int, default=500, help="Max |k| for --hunt-icosa-cube")
    p.add_argument("--hunt-equatorial-cube", action="store_true", help="Hunt pure-binary 8-prime equatorial anti-palindrome cube")
    p.add_argument("--floor", type=int, default=19, help="Odd floor a for --hunt-equatorial-cube")
    p.add_argument("--verify-archive", metavar="JSON_FILE", help="Verify SHA-256 and re-prove every record in an archive")
    p.add_argument("--out", default="cubocta_orbit24_census.json", help="Output JSON archive path")
    p.add_argument("--full-triangle", action="store_true", help="Include small b < a/3 (strictly deterministic via 13-base MR for a<=80)")
    p.add_argument("--no-c", action="store_true", help="Disable C99 sieve (force Pure Python)")
    args = p.parse_args()

    if args.self_test:
        run_self_tests(disable_c=args.no_c)
        return
    if args.verify_archive:
        verify_archive_file(args.verify_archive)
        return
    if args.list_orbits:
        orbs = get_cuboctahedral_18_orbits()
        print("=== ALL 18 (6 + 12) CUBOCTAHEDRAL V4-ADMISSIBLE ORBITS ON (Z/24Z)^2 ===")
        print("\nGroup A: m = 6 (a == 2 mod 4, 2/4 Galois Edge / Double-Split Corridor):")
        for o in [x for x in orbs if x[0] % 4 == 2]:
            print(f"  {o}")
        print("\nGroup B: m = 12 (a == 3 mod 4, 4/4 Exact Galois-Cube Bijection onto F2):")
        for o in [x for x in orbs if x[0] % 4 == 3]:
            tag = "  <-- ICONIC (19, 9, 10)" if o == (19, 9, 10) else ""
            print(f"  {o}{tag}")
        return

    ast_zero_rng_audit_file(__file__)

    if args.hunt_icosa_cube:
        res = hunt_icosa_cubes_8p(k_max=args.k_max)
        Path(args.out).write_text(json.dumps(res, indent=2), encoding="utf-8")
        print(f"[DONE] Found {res['hits_found']} 8-prime 3D Galois cubes in |k|<={args.k_max} -> {args.out}")
        print(f"  SHA-256: {res['sha256_archive']}")
        return

    if args.hunt_equatorial_cube:
        res = hunt_equatorial_cube_8p(floor_a=args.floor)
        Path(args.out).write_text(json.dumps(res, indent=2), encoding="utf-8")
        print(f"[DONE] Floor a={args.floor}: {res['total_prime_pairs']} equatorial pairs, cube edges={res['cube_edges_covered']} -> {args.out}")
        print(f"  SHA-256: {res['sha256_archive']}")
        return

    modes = [m.strip() for m in args.modes.split(",") if m.strip()]
    for m in modes:
        assert m in MODE_TO_ID, f"Unknown mode: {m}"

    if args.orbit:
        targets = [tuple(int(x.strip()) for x in args.orbit.split(","))]
    elif args.only_open:
        targets = list(OPEN_ORBITS_DEFAULT)
    else:
        targets = get_cuboctahedral_18_orbits()

    print("=" * 94)
    print(f"CUBOCTA-24 HUNTER ({ENGINE_VERSION}) | Targets: {len(targets)} orbit(s) | Range: [{args.a_min}, {args.a_max}]")
    print(f"Modes: {modes} | Sieve: p <= {args.sieve_limit:,} | Workers: {args.workers} | Arith: {'gmpy2' if HAS_GMPY2 else 'Stdlib'}")
    print("=" * 94)
    t_all = time.time()
    orbit_results = []
    for a0, b0, c0 in targets:
        r = hunt_single_orbit(
            a0, b0, c0, modes, a_min=args.a_min, a_max=args.a_max,
            sieve_limit=args.sieve_limit, max_hits=args.max_hits,
            workers=args.workers, full_triangle=args.full_triangle, disable_c=args.no_c, verbose=True,
        )
        orbit_results.append(r)

    populated = sum(1 for r in orbit_results if r["hits_found"] > 0)
    bundle = {
        "author": AUTHOR_NAME, "orcid": AUTHOR_ORCID, "repository": REPO_URL,
        "engine": ENGINE_VERSION,
        "range_a": [args.a_min, args.a_max],
        "modes": modes, "sieve_limit": args.sieve_limit,
        "orbits_searched": len(orbit_results),
        "orbits_populated": populated,
        "elapsed_total_sec": round(time.time() - t_all, 3),
        "orbits": orbit_results,
    }
    bundle["sha256_archive"] = hashlib.sha256(json.dumps(bundle, sort_keys=True).encode("utf-8")).hexdigest()
    Path(args.out).write_text(json.dumps(bundle, indent=2), encoding="utf-8")
    print("-" * 94)
    print(f"CENSUS COMPLETE: {populated}/{len(orbit_results)} orbits populated in {bundle['elapsed_total_sec']}s -> {args.out}")
    print(f"  Archive SHA-256: {bundle['sha256_archive']}")
    print("=" * 94)


if __name__ == "__main__":
    main()
