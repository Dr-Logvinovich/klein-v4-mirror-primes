#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
STANDALONE INDEPENDENT VERIFIER FOR BILATERAL KLEIN V_4 MIRROR PRIMES
=====================================================================
Authors: Victor Logvinovich (ORCID: 0009-0007-2040-6955, https://github.com/Dr-Logvinovich/)
         Jean-Claude Perez (ORCID: 0000-0001-6446-2042, Luc Montagnier Foundation)
License: MIT License (Zero external dependencies — Pure Python 3 standard library!)

Verifies any 4-integer Bilateral Certificate (mode, a, b, w_N, w_R) from scratch:
  - Mode "+1": Proth (R+) + Bilateral Pocklington (N+) in band 2b+1 <= a <= 3b
  - Mode "-1": Riesel LLR (R-, Q=1) + Bilateral Morrison (N-, Q=-1) in 2b+1 <= a <= 3b-2

Usage:
  python3 verify_certificate_standalone.py -1 3707 1338 8 3
  python3 verify_certificate_standalone.py +1 2105 815 3 5
"""

import hashlib
import sys
import time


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


def verify(mode, a, b, w_n, w_r):
    t0 = time.time()
    c = a - b
    assert b >= 1 and a >= 2 * b + 1

    if mode == "+1":
        assert 2 * b + 1 <= a <= 3 * b, "Outside 100% bilateral proven band 2b+1 <= a <= 3b"
        N = (1 << a) + (1 << b) + 1
        R = ((1 << b) + 1) * (1 << c) + 1
        assert bin(N)[2:][::-1] == bin(R)[2:], "Mirror mismatch!"
        assert bin(N).count("1") == 3 and bin(R).count("1") == 3
        assert pow(w_r, (R - 1) >> 1, R) == R - 1, "Proth proof FAILED!"
        assert pow(w_n, (N - 1) >> 1, N) == N - 1, "Bilateral Pocklington proof FAILED!"
        law = "Proth + Bilateral Pocklington (+1)"
    elif mode == "-1":
        assert b >= 3 and 2 * b + 1 <= a <= 3 * b - 2, "Outside 100% bilateral proven band 2b+1 <= a <= 3b-2"
        N = (1 << (a + 1)) - (1 << b) - 1
        R = ((1 << (b + 1)) - 1) * (1 << c) - 1
        assert bin(N)[2:][::-1] == bin(R)[2:], "Mirror mismatch!"
        assert bin(N)[2:].count("0") == 1 and bin(R)[2:].count("0") == 1
        assert jacobi(w_r - 2, R) == 1 and jacobi(w_r + 2, R) == -1, "Invalid LLR Jacobi!"
        u = lucas_v_q1((1 << (b + 1)) - 1, w_r, R)
        for _ in range(c - 2):
            u = (u * u - 2) % R
        assert u == 0, "Riesel LLR proof FAILED!"
        assert jacobi(w_n * w_n + 4, N) == -1, "Invalid Morrison Jacobi!"
        v = lucas_v_qneg1((1 << (a + 1 - b)) - 1, w_n, N)
        v = (v * v + 2) % N
        for _ in range(b - 2):
            v = (v * v - 2) % N
        assert v == 0, "Bilateral Morrison (Q=-1) proof FAILED!"
        law = "Riesel LLR (Q=1) + Bilateral Morrison (Q=-1)"
    else:
        raise ValueError("mode must be +1 or -1")

    sha = hashlib.sha256(f"KLEIN_V4_MIRROR_V2|{mode}|{a}|{b}|{w_n}|{w_r}".encode("ascii")).hexdigest()
    print(f"[PROVEN 100% DETERMINISTICALLY in {time.time() - t0:.2f}s]")
    print(f"  Authors:     Victor Logvinovich & Jean-Claude Perez (https://github.com/Dr-Logvinovich/)")
    print(f"  Mode & Law:  {mode} | {law}")
    print(f"  Certificate: (a={a}, b={b}, w_N={w_n}, w_R={w_r})")
    print(f"  Size:        {a + 1} bits | {len(str(N))} exact decimal digits")
    print(f"  SHA-256:     {sha}")


if __name__ == "__main__":
    if len(sys.argv) != 6:
        print("Usage: python3 verify_certificate_standalone.py <+1|-1> <a> <b> <w_N> <w_R>")
        sys.exit(1)
    verify(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
