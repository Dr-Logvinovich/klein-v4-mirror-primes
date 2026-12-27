#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
========================================================================================
STANDALONE ZERO-DEPENDENCY DETERMINISTIC VERIFIER (KLEIN V_4 OMNI v5.2.1)
========================================================================================
Pure Python 3 standard library ONLY (zero external dependencies, Zero-RNG).
Independently verifies 4-integer primality certificates for ALL bilateral pair modes:
  +1, -1, antisense+, antisense-, goldbach, twin+, twin-

Usage:
  python3 verify_omni_standalone.py -1 3707 1338 8 3
  python3 verify_omni_standalone.py +1 2647 910 5 3
  python3 verify_omni_standalone.py twin- 89 32 1 7
  python3 verify_omni_standalone.py goldbach 19 9 5 5
  python3 verify_omni_standalone.py --self-test
========================================================================================
"""

import hashlib
import math
import sys
import time

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def jacobi(a, n):
    a %= n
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


def lucas_v_q1(k, P, mod):
    assert k >= 0
    P %= mod
    v0, v1 = 2, P
    for bit in bin(k)[2:]:
        if bit == "1":
            v0 = (v0 * v1 - P) % mod
            v1 = (v1 * v1 - 2) % mod
        else:
            v1 = (v0 * v1 - P) % mod
            v0 = (v0 * v0 - 2) % mod
    return v0


def lucas_v_qneg1(k, P, mod):
    assert k >= 0
    P %= mod
    D = (P * P + 4) % mod
    inv2 = (mod + 1) >> 1
    U, V, Qk = 0, 2 % mod, 1
    for bit in bin(k)[2:]:
        U, V = (U * V) % mod, (V * V - 2 * Qk) % mod
        Qk = (Qk * Qk) % mod
        if bit == "1":
            U, V = ((P * U + V) * inv2) % mod, ((D * U + P * V) * inv2) % mod
            Qk = (-Qk) % mod
    return V


def check_proth_pocklington(n, w):
    assert pow(w, (n - 1) >> 1, n) == n - 1, f"Proth/Pocklington witness {w} FAILED!"


def check_llr(k, c, P):
    R = (k << c) - 1
    assert jacobi(P - 2, R) == 1 and jacobi(P + 2, R) == -1, f"Invalid LLR Jacobi P={P}"
    u = lucas_v_q1(k, P, R)
    for _ in range(c - 2):
        u = (u * u - 2) % R
    assert u == 0, f"LLR witness P={P} FAILED!"


def check_morrison_qneg1(n, b, u_odd, P):
    assert jacobi(P * P + 4, n) == -1, f"Invalid Morrison Jacobi P={P}"
    v = lucas_v_qneg1(u_odd, P, n)
    v = (v * v + 2) % n
    for _ in range(b - 2):
        v = (v * v - 2) % n
    assert v == 0, f"Morrison Q=-1 witness P={P} FAILED!"


def verify_pair(mode, a, b, w_n, w_r):
    t0 = time.time()
    c = a - b
    assert a >= 2 * b + 1 and b >= 1, "Requires a >= 2b + 1, b >= 1"

    if mode == "+1":
        assert 2 * b + 1 <= a <= 3 * b, "Outside Mode +1 bilateral band (2b+1 <= a <= 3b)"
        N = (1 << a) + (1 << b) + 1
        R = ((1 << b) + 1) * (1 << c) + 1
        assert bin(N)[2:][::-1] == bin(R)[2:], "Mirror mismatch!"
        check_proth_pocklington(R, w_r)
        check_proth_pocklington(N, w_n)
        canon = f"KLEIN_V4_MIRROR_V2|+1|{a}|{b}|{w_n}|{w_r}"

    elif mode == "-1":
        assert b >= 3 and (2 * b + 1 <= a <= 3 * b - 2), "Outside Mode -1 bilateral band"
        N = (1 << (a + 1)) - (1 << b) - 1
        R = ((1 << (b + 1)) - 1) * (1 << c) - 1
        assert bin(N)[2:][::-1] == bin(R)[2:], "Mirror mismatch!"
        check_llr((1 << (b + 1)) - 1, c, w_r)
        check_morrison_qneg1(N, b, (1 << (a + 1 - b)) - 1, w_n)
        canon = f"KLEIN_V4_MIRROR_V2|-1|{a}|{b}|{w_n}|{w_r}"

    elif mode == "antisense+":
        assert 2 * b + 1 <= a <= 3 * b
        N = (1 << a) + (1 << b) + 1
        R = ((1 << (b + 1)) - 1) * (1 << c) - 1
        check_proth_pocklington(N, w_n)
        check_llr((1 << (b + 1)) - 1, c, w_r)
        canon = f"KLEIN_V4_OMNI_V5|antisense+|{a}|{b}|{w_n}|{w_r}"

    elif mode == "antisense-":
        assert b >= 3 and (2 * b + 1 <= a <= 3 * b - 2)
        N = (1 << (a + 1)) - (1 << b) - 1
        R = ((1 << b) + 1) * (1 << c) + 1
        check_morrison_qneg1(N, b, (1 << (a + 1 - b)) - 1, w_n)
        check_proth_pocklington(R, w_r)
        canon = f"KLEIN_V4_OMNI_V5|antisense-|{a}|{b}|{w_n}|{w_r}"

    elif mode == "goldbach":
        N = ((1 << b) + 1) * (1 << c) + 1
        R = ((1 << (b + 1)) - 1) * (1 << c) - 1
        assert N + R == 3 * (1 << a)
        check_proth_pocklington(N, w_n)
        check_llr((1 << (b + 1)) - 1, c, w_r)
        canon = f"KLEIN_V4_OMNI_V5|goldbach|{a}|{b}|{w_n}|{w_r}"

    elif mode == "twin+":
        assert b >= 3 and (2 * b + 2 <= a <= 3 * b - 1)
        N = (1 << a) + (1 << b) - 1
        R = N + 2
        check_morrison_qneg1(N, b, (1 << (a - b)) + 1, w_n)
        check_proth_pocklington(R, w_r)
        canon = f"KLEIN_V4_OMNI_V5|twin+|{a}|{b}|{w_n}|{w_r}"

    elif mode == "twin-":
        assert b >= 3 and (2 * b + 1 <= a <= 3 * b - 2)
        N = (1 << (a + 1)) - (1 << b) - 1
        R = N + 2
        check_morrison_qneg1(N, b, (1 << (a + 1 - b)) - 1, w_n)
        check_proth_pocklington(R, w_r)
        canon = f"KLEIN_V4_OMNI_V5|twin-|{a}|{b}|{w_n}|{w_r}"

    else:
        raise ValueError(f"Unsupported mode: {mode}")

    dt = time.time() - t0
    sha = hashlib.sha256(canon.encode("ascii")).hexdigest()
    digits = len(str(N))
    print(f"[PROVEN 100% DETERMINISTIC] mode={mode} | a={a}, b={b} ({a+1} bits, {digits} digits) | "
          f"cert=({w_n}, {w_r}) | {dt:.3f}s | SHA-256: {sha}")
    return sha


def verify_goldbach_2k(k, a, b, w_p, P_q):
    t0 = time.time()
    assert b >= 3 and (2 * b + 1 <= a < k <= 3 * b - 1), "Outside 100% deterministic goldbach-2k band!"
    s, t = a - 2 * b, k - a
    D = (1 << s) * ((1 << t) - 1)
    z = math.isqrt(4 * D + 1)
    assert z * z != 4 * D + 1, "Composite Ramanujan-Nagell / 4D+1 = z^2 point!"
    p_val = (1 << a) + (1 << b) + 1
    q_val = (1 << k) - p_val
    assert p_val + q_val == (1 << k) and (p_val & q_val) == 1
    check_proth_pocklington(p_val, w_p)
    check_morrison_qneg1(q_val, b, (1 << (k - b)) - (1 << (a - b)) - 1, P_q)
    dt = time.time() - t0
    canon = f"KLEIN_V4_GOLDBACH2K_V5|{k}|{a}|{b}|{w_p}|{P_q}"
    sha = hashlib.sha256(canon.encode("ascii")).hexdigest()
    print(f"[PROVEN 100% DETERMINISTIC] mode=goldbach-2k | 2^{k} = (2^{a}+2^{b}+1) + q (p&q=1, {len(str(q_val))}d) | "
          f"cert=({w_p}, {P_q}) | {dt:.3f}s | SHA-256: {sha}")
    return sha


def self_test():
    s1 = verify_pair("-1", 3707, 1338, 8, 3)
    assert s1 == "9bb13f97ecdb345e62cec7d057541286de01cdf1203b0b69baf01e542def99b3"
    s2 = verify_pair("+1", 2647, 910, 5, 3)
    assert s2 == "ea79ae12c5c50374a29533d5564065bdd321131f40078b2990cb2de5f64daa56"
    verify_pair("goldbach", 19, 9, 5, 5)
    verify_pair("antisense+", 19, 9, 3, 5)
    verify_pair("antisense-", 19, 9, 1, 5)
    verify_pair("twin+", 15, 6, 3, 5)
    verify_pair("twin-", 89, 32, 1, 7)
    s142 = verify_goldbach_2k(142, 141, 51, 3, 1)
    assert s142 == "8caca5cf9720ce0e33edfb0d44c60c2b0449033465202453e90b4b8e2d7c5228"
    verify_goldbach_2k(79, 76, 33, 11, 3)
    verify_goldbach_2k(75, 69, 34, 5, 3)
    print("ALL 10/10 STANDALONE PURE-PYTHON VERIFICATIONS PASSED!")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
    elif len(sys.argv) == 6:
        verify_pair(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif len(sys.argv) == 7 and sys.argv[1] == "goldbach-2k":
        verify_goldbach_2k(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]))
    else:
        print("Usage: python3 verify_omni_standalone.py <mode> <a> <b> <w_N> <w_R>")
        print("   or: python3 verify_omni_standalone.py goldbach-2k <k> <a> <b> <w_p> <P_q>")
        print("   or: python3 verify_omni_standalone.py --self-test")
        sys.exit(1)
