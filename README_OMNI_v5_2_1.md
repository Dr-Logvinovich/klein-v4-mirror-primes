# Bilateral Klein V4 OMNI Number-Theory Suite (`v5.2.1-OMNI-HARDENED`)

Audit-hardened Zero-RNG deterministic computational number-theory suite by **Victor Logvinovich** & **Jean-Claude Perez** (MIT License).

## What Was Fixed in `v5.2.1-OMNI-HARDENED`

1. **Pure-ASCII Buffer Fill (`sieve_goldbach_2k_floor`):** Replaced raw byte literal with `bytes([1]) * cnt` (0 control bytes across all files in the suite).
2. **Degenerate `k = 4` Boundary Fix (`goldbach-2k --full-triangle`):** Guarded `s_gap == t_gap` with `(b >= 2 or s_gap >= 2)` (and `y * 2^b - 1 > 1` in `is_goldbach2k_ramanujan_nagell_composite`), restoring the unique small pair `(4, 3, 1)` ($11 + 5 = 16$, where the second factor is $1$). Exhaustive brute-force verification now matches 100% on $k = 4 \dots 36$ and $a = 4 \dots 35$ across all 14 modes.
3. **Lossless Multi-Session `--resume` Scan Certificates:** `.state.json` now persists `hits` alongside cumulative `tot_cands`, `tot_surv_tested`, `tot_dead_thm`, and `elapsed_sec`, so a resumed scan produces the exact same `hits_count` and `hits` in `--scan-cert` as an uninterrupted run (while still refusing mismatched configs via SHA-256 fingerprint).
4. **Zero Compiler Warnings:** Fixed LaTeX `\\;` escape sequences in `export_latex_and_oeis` (0 `SyntaxWarning` / `DeprecationWarning` on Python 3.12+).
5. **Clean Markdown / LaTeX Documentation:** Repaired `\bmod` and `\neq` escapes in README; added Self-Test `PASS 23/23` (**41/41** total Zero-RNG checks).

## Level-A Proven Theorems Integrated into the Engine

1. **Unconditional Fermat Divisibility Theorem for `goldbach-2k` ($k = 2^m \ge 8$):**
   For every power of two $k = 2^m \ge 8$ and **every** pair $1 \le b < a < k$ (full triangle, no band restriction), letting $r = v_2(a - b) \in \{0, \dots, m - 1\}$, the entire $r$-th Fermat number $F_r = 2^{2^r} + 1$ strictly divides $q = 2^k - 2^a - 2^b - 1$ (with $q \ge 2^{k-2} - 1 > F_{m-1} \ge F_r$). Hence **zero** weight-3 carry-free Goldbach decompositions exist for any $2^{2^m}$ ($m \ge 3$). The engine skips all $k = 2^m \ge 8$ in $O(1)$ time.
2. **Theorem B (Exact `{3, 5}` Mod-4 Lock for `goldbach-2k`, $k \ge 5$):**
   Only `1/16` residue cells $(a, b) \bmod 4$ survive when $4 \mid k$ (strictly $(3, 3) \bmod 4$), giving a **4x C99 sieve speedup** at $k \equiv 0 \pmod 4$, and `3/16`--`4/16` cells for $k \equiv 1, 2, 3 \pmod 4$.
3. **2-Adic Shielding Obstruction ($+1$ vs. $-1$ Asymmetry):**
   Complete prime shielding requires $2^a \equiv -1 \pmod p$ for Mode $+1$ vs. $2^{a+1} \equiv 1 \pmod p$ for Mode $-1$. In Mode $+1$, shielding $p = 3$ requires odd $a$ while shielding $p = 5$ requires $a \equiv 2 \pmod 4$ (even), making simultaneous $\{3, 5\}$ shielding impossible; Mode $-1$ shields all primes simultaneously whenever $\mathrm{ord}_p(2) \mid (a + 1)$.
4. **Explicit Cubic-Band Primality Proofs ($F = 2^b > N^{1/3}$):**
   Because $F = 2^b$ is a pure power of 2, Euler-Jacobi and Morrison ($Q = -1$) need no extra GCD or lower-index checks, and the 2-factor equation inside $N < (F \pm 1)^3$ produces an exact algebraic contradiction across all 5 forms ($N_+, U_+, N_-, T_-, q$; for `goldbach-2k`, guarded by $4D + 1 \neq \square$, i.e. Ramanujan-Nagell).

## Epistemic Firewall (Strict Separation of Claims)

| Claim | Epistemic Level |
| :--- | :--- |
| All 6 dead-floor covering theorems, cubic-band proofs ($N_+, U_+, N_-, T_-, q$), 2-adic shielding obstruction, Ramanujan-Nagell guard, Stern-Goldbach bijection, Fermat $k = 2^m \ge 8$ impossibility | **Level A (Proven Algebraically)** |
| Mode `-1` "0% dead floors observed up to $M = 2520$", truncated singular-series resonant scores (`--list-resonant`), Hardy-Littlewood density constants | **Level B (Finite Census / Heuristic)** |
| Infinitude of mirror pairs, twins, Sophie Germain chains; classical Goldbach conjecture for all even $2n$ (weight-3 `goldbach-2k` is **false** for all $k = 2^m \ge 8$ and 21 values in $[6, 130]$) | **Level O (Open / Refuted for wt-3 $2^k$)** |

## Quick Start (41/41 Zero-RNG Self-Tests)

```bash
python3 bilateral_mirror_hunter_v5_2_1_omni.py --self-test   # 23/23 PASS
python3 near_palindrome_ray_hunter.py --self-test             #  8/8 PASS
python3 verify_omni_standalone.py --self-test                 # 10/10 PASS (incl. 43d 2^142!)

# Independently verify the 43-digit Carry-Free Goldbach record (2^142) with pure Python:
python3 verify_omni_standalone.py goldbach-2k 142 141 51 3 1

# Hunt a 1,000+ digit 100%-proven Carry-Free Goldbach decomposition on 2^k (k == 1,2,3 mod 4):
python3 bilateral_mirror_hunter_v5_2_1_omni.py --mode goldbach-2k --a-start 3331 --a-end 3321 --max-hits 1
```
