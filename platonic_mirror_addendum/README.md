# Platonic Mirror-Bicone Prime Architectures — Addendum (`v2.3`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../LICENSE)
[![Addendum](https://img.shields.io/badge/Addendum-v2.3%20Platonic%20Mirror--Bicone-6b21a8.svg)](platonic_mirror_bicone_addendum_v2_3.pdf)
[![Engine](https://img.shields.io/badge/Engine-platonic__mirror__omni__v2__3.py-0f766e.svg)](platonic_mirror_omni_v2_3.py)
[![Zero-RNG](https://img.shields.io/badge/Audit-AST%20Zero--RNG%2044%2F44%20PASS-2e7d32.svg)](platonic_mirror_omni_v2_3.py)
[![Theorems](https://img.shields.io/badge/Level--A-14%20Unconditional%20Theorems-183e6c.svg)](proof_certificate_platonic_mirror_omni_v2_3.json)
[![Flagship](https://img.shields.io/badge/Icosa--Proth%20P23-1%2C273%20Digits-a81c30.svg)](hunt_deep_mac.json)

### Möbius Two-Bowl Dominance, Closed-Form Cyclic Extinction, Cyclotomic Immunity Ceilings, Complete BLS $`(n+1)`$ Lucas Braids, and Mirror Frobenius Product Laws in $`K = \mathbb{Q}(\sqrt{2}, \sqrt{3}, \sqrt{5})`$

**Authors:**
* **Victor Logvinovich** ([ORCID 0009-0007-2040-6955](https://orcid.org/0009-0007-2040-6955) · [GitHub](https://github.com/Dr-Logvinovich/)) — Master of Physical and Mathematical Sciences, Researcher in Pedagogical Sciences (Mathematics), Kobrin, Belarus (`lomakez@icloud.com`).
* **Jean-Claude Perez** ([ORCID 0000-0001-6446-2042](https://orcid.org/0000-0001-6446-2042)) — PhD in Mathematics and Computer Science, Retired IBM European AI Research Centre, Montpellier; Luc Montagnier Foundation, France (`jeanclaudeperez2@gmail.com`).

> **Supplement Paper (12 pp., January 2027):** [`platonic_mirror_bicone_addendum_v2_3.pdf`](platonic_mirror_bicone_addendum_v2_3.pdf) · **LaTeX Source:** [`platonic_mirror_bicone_addendum_v2_3.tex`](platonic_mirror_bicone_addendum_v2_3.tex)  
> **Parent Repository (`v2.0-OMNI`):** [`klein-v4-mirror-primes`](../README.md) · **Master Certificate:** [`proof_certificate_platonic_mirror_omni_v2_3.json`](proof_certificate_platonic_mirror_omni_v2_3.json)

---

## Overview

This self-contained supplement extends Release `v2.0-OMNI` with **14 unconditional zero-free-parameter theorems (Level A)** and a standalone one-command Zero-RNG C99/Python prover & record hunter ([`platonic_mirror_omni_v2_3.py`](platonic_mirror_omni_v2_3.py), **32/32 self-tests**, including **8/8** forged-certificate tamper rejections).

It resolves two structural questions left open by `v2.0-OMNI`:
1. **Why does the Mersenne anti-trinomial bowl ($`N_- = 2^{a+1} - 2^b - 1`$) systematically dominate the Fermat trinomial bowl ($`N_+ = 2^a + 2^b + 1`$)?**  
   Through the exact Möbius linking identity $`\tau(u) = \sigma(-2u)`$ between elliptic $`\sigma(u) = -1/(u+1)`$ (order 3) and hyperbolic $`\tau(u) = 1/(2u-1)`$ (multiplier $`-2`$), we prove $`L_p^- \ge L_p^+`$ unconditionally for **every** even-order prime $`p \gt 3`$ (exact edge isometry $`A_p^+ \equiv A_p^-`$) and **every** odd-order index-2 prime $`p \equiv 7 \pmod 8`$ (exact cyclotomy $`A_p^+ - A_p^- \equiv +1`$) — covering **>90% of all primes** (`386/428` below `3,000`).
2. **How do higher-weight Platonic orbits and bilateral mirror pairs behave in $`K = \mathbb{Q}(\sqrt{2}, \sqrt{3}, \sqrt{5})`$?**  
   We prove universal $`S_k`$ extinction across all five Platonic solids in every base $`B \ge 2`$, derive the exact closed-form cyclic survivor count $`S(k)`$ proving uniqueness of the Tetrahedron ($`k = 3`$), and establish the **Mirror Frobenius Product Law (Theorem 11)** showing that $`\mathrm{Frob}_K(N) \cdot \mathrm{Frob}_K(R)`$ depends **solely on $`a \bmod 4`$** — locking double completely-split mirror pairs strictly to $`a \equiv 2 \pmod 4`$.

---

## Fourteen Machine-Verified Level-A Theorems (`v2.3.1`)

| # | Theorem | Core Result |
| :-: | :--- | :--- |
| **1** | **Counter-Rotation & Closed Trinomial Mod-3 Wave** | $`B^{-a}R(N) \equiv N(B^{-1}) \pmod p`$ + exact closed trinomial formula for $`d_3(a, w)`$ (both even & odd $`a`$), proving $`V_4`$ palindrome invariance and $`(3/4)^{a/2}`$ equatorial damping |
| **2** | **Universal Platonic $`S_k`$ Extinction & Closed $`S(k)`$** | Generalized Fermat $`F_m(B) = B^{2^m} + 1`$ kills every $`S_k`$-orbit of all 5 Platonic solids ($`V \in \{4,6,8,12,20\}`$) in every base $`B \ge 2`$; exact modular cyclic survivor count $`S_M(k) = \sum_{1\le u\le k-1,\,k-2u\not\equiv\pm 1\pmod M}\binom{k-1}{u}`$ ($`M=F_m(B)\ge 3`$, odd $`k`$): equals $`S_\infty(k) = 2^{k-1}-1-\binom{k}{(k-1)/2}`$ for $`M \ge k`$, collapses to Lichtenberg $`S_3(k)=L(k-2)-[3\mid k]`$ ($`S_3(7)=21`$) at $`M=3`$, and proves $`S_M(k)=0 \iff k=3`$ for all $`(B,m)\ne(3,0)`$ |
| **3** | **Platonic Immunity Ceilings & $`\Phi_{|G|}(2)`$ Tower** | Exact ceilings $`p_{\min} \le 61`$ (Fermat, $`M=60`$, twins $`37, 49 \bmod 60`$, record $`d=-743`$), $`p_{\min} \le 13`$ (Mersenne, $`M=12`$), Mirror Chiral Wall $`p_{\min} \le 5`$ ($`M=4`$); prime $`\Phi_{120}(2) = 4{,}562{,}284{,}561 \equiv 1 \pmod{240}`$; compact Proth generator $`P_{23}(c) = (2^c+1)2^{c+23}+1`$ (100% immune to all 16 primes $`\lt 59`$) |
| **4** | **Möbius Dynamics & Exact Two-Bowl Dominance** | $`\tau(u) = \sigma(-2u)`$ with $`\mathrm{eig}(\sigma\circ\tau) = -1 \pm \sqrt{3} \in \mathbb{Q}(\sqrt{3})`$: proves $`A_p^+ \equiv A_p^-`$ ($`L_p^- - L_p^+ \in \{0,2\}`$) for even $`\mathrm{ord}_p(2)`$ and $`A_p^+ - A_p^- \equiv +1`$ ($`L_p^- - L_p^+ \in \{1,3\}`$) for odd-order $`e=2`$; Fermat beats Mersenne **only** at odd-order $`e \ge 4`$ (`< 6%` of primes); manual CRT proof $`L^+(12) = 6\cdot 7 - 12 = 30`$, $`L^-(12) = 9\cdot 8 - 12 = 60`$ |
| **5** | **Dead Diagonals & Tight Cubic-Band BLS3 ($`c \ge \delta`$)** | Exact dead diagonals on $`M=12`$ (`+1`: 25%, `-1`: 0%, `v4`: 50% $`\to`$ 12 nodes); strict proof that $`c \ge \delta`$ is 100% sufficient ($`m(F+1) \le Q \le F`$ contradiction); Euler–Jacobi pseudoprime guard (`49141 = 157 * 313`) |
| **6** | **Platonic Conductors & Klein Kernel in $`K`$** | $`\sqrt{3}`$-branch conductors of $`K = \mathbb{Q}(\sqrt{2},\sqrt{3},\sqrt{5})`$ equal $`\{12, 24, 60, 120\} = \{|A_4|, |S_4|, |A_5|, |I_h|\}`$; Frobenius kernel $`\{1, 49, 71, 119\} \cong V_4 \le (\mathbb{Z}/120\mathbb{Z})^\times`$ |
| **7** | **Mirror-GCD, Weight-4 Short-Circuit & $`\Phi_3(2^b)`$ Firewalls** | $`p \mid \gcd(N^\pm, R^\pm) \implies \mathrm{ord}_p(2) \mid \delta`$ (e.g., $`8191 = M_{13}`$ at $`\delta=13`$, $`3 \nmid \delta \implies \gcd(N_+, R_+) \mid 3`$ ($`= 1`$ whenever $`3 \nmid N_+`$ or $`\delta`$ odd)); $`g_1 = g_3 \implies (1+2^{g_1})(1+2^{g_1+g_2})`$; $`\Phi_3(2^b)`$ prime only if $`b = 3^k`$ (composite for $`k=3..6`$) |
| **8** | **3D-Pyramid Complete BLS $`(n+1)`$ Lucas Braids** | Mersenne 2-zero $`\mathbb{Z}_3^-`$ even-gap lock (`69/1728` live mod 12); **100% deterministic complete BLS $`(n+1)`$ Lucas proofs** of the 32d `(24,36,44)`, 33d `(28,40,40)`, and 39d `(10,86,32)` prime braids (zero PRP); Layer-2 $`V_4`$-$`w_4`$ dead floor $`a \equiv 7 \pmod{12}`$ (`144/1728`) |
| **9** | **Staircase Odd-Step Lock & Weight Slicing $`w(p)`$** | Greedy bit-climbing prime staircases from `3` have strictly odd step heights for all $`k \ge 4`$ (verified through $`e_8 = 207`$; BPSW-PRP $`e_9 = 1752`$); $`w(p) = 2 \iff 2 \mid \mathrm{ord}_p(2)`$, with $`w(31) = 5`$, $`w(89) = 4`$, $`w(127) = 7`$ (exact unbounded BFS) |
| **10** | **CRT Bus Non-Independence & $`r \gt d`$ Epistemic Scope** | CRT bus covers `1/24` ($`M=12`$) and `1/4800` ($`M=60`$); non-universal ratios $`L^-/L^+ \in \{2.000, 1.526, 1.817, 1.966\}`$ on $`M \in \{12, 20, 24, 36\}`$; strict epistemic separation of finiteness heuristics **Conjectures L-A & L-B** (Level B/O) |
| **11** | **Mirror Frobenius Product Law in $`K`$** | For every bilateral mirror pair with $`b, c \ge 3`$ and $`\gcd(NR, 30) = 1`$, $`\mathrm{Frob}_K(N)\cdot\mathrm{Frob}_K(R)`$ depends **only on $`a \bmod 4`$**: `(+1,-1,-1)` for odd $`a`$, `(+1,+1,-1)` for $`a \equiv 0 \pmod 4`$ (Mersenne; Fermat dead), and **`(+1,+1,+1)` locked** for $`a \equiv 2 \pmod 4`$ — uniquely allowing double completely-split pairs in $`K`$ (realized by 118d pair `(390, 151)`, $`N_- \equiv R_- \equiv 119 \pmod{120}`$) |
| **12** | **Galois-Cube Bijection, Layer-2 Obstruction & Shifted Quartets** | On live Layer-1 ($`w=3`$) floors $`a \equiv 3 \pmod 4`$, `comp` preserves $`(3|\cdot)`$ and flips $`(5|\cdot)`$ (mod-5 fixed point $`-2^a`$ blocked by $`5|R_+`$ or $`3|N_+`$), giving an exact **4/4 bijection** of $`V_4`$ onto the $`\sqrt{2}`$-split face $`\mathcal{F}_2`$ (realized by `(19,9)`); exhaustively over all 64 mod-4 classes, **no** Layer-2 ($`w=4`$) quartet with $`g_1,g_3 \ge 3`$ exceeds **3/4** vertices; MacBook Pro C99 scans ($`a \le 5000`$) certify the unique **15d** $`\Delta=2`$ inter-floor quartet `(47, 17)` (`3/4` vertices) and `0` hits for $`\Delta=3`$ |
| **13** | **Cuboctahedral $`M=12 \to M=24`$ Lifting Law & Complete `18/18` Orbit Proofs** | Exact Fermat immunity to $`F_2=17`$ ($`\varnothing`$ overlap with $`V_4`$-live mod 4), uniform $`3/4`$ Mersenne slice ($`48 \to 36 = 12 \oplus 24`$), $`0/48`$ killed by $`\Phi_{24}(2)=241`$, yielding **`6 + 12 = 18`** unordered mirror orbits — **all 18/18 deterministically populated** (incl. Aurifeuillean Pocklington $`n-1`$ + Morrison/BLS $`n+1`$ proofs for `(15,17,22)` [99d] & `(15,5,10)` [85d] and 1,117d `(11,17,18)`) |
| **14** | **27-Point Kronecker Crystal, $`\pm 60k`$ 8-Prime 3D Cubes & Lichtenberg--$`V_4`$ Bridge** | Exact $`(1+2)^3 = 1+6+12+8`$ Kronecker crystal over $`\mathbb{Z}/120\mathbb{Z}`$ (21-point real-$`K`$ sub-crystal); icosahedral $`\pm 60k`$ reflection lifts `(19,9)` to 18 exact 8-prime 3D cubes ($`\sum\mathrm{Frob}_K=(0,0,0)`$, Type-I $`k=113`$ mean $`3\cdot 2^{18}`$); odd-floor double-split obstruction + first pure-binary 8/8 equatorial cube at $`a=19`$ + twin neck $`3\cdot 2^{18}\pm 1`$; exact Perez Difference Triangle $`S(n,k)`$ / Lichtenberg `A000975` identity $`N_+\oplus N_- = 2^a-2 = 3L(a-1)`$ |

---

## Verified Deterministic Records (Intel MacBook Pro Deep Run)

| Family / Status | Parameters | Digits | Witnesses | $`a \bmod 4`$ | $`\mathrm{Frob}_K(N) \to \mathrm{Frob}_K(R)`$ | Proof Method |
| :--- | :--- | ---: | :---: | :---: | :--- | :--- |
| **Icosahedral $`P_{23}(c)`$** | `c=2102, a=4227, b=2125` | **1,273** | `w=3` | `3` | `[+1,-1,+1]` | Proth (34 primes in $`c \le 3500`$; 2 mirrors) |
| **Mirror `-1` (MacBook redisc.)** | `a=2176, b=761, c=1415` | **656** | `(12, 3)` | `0` | `[+1,+1,+1] -> [+1,+1,-1]` | Bilateral Morrison $`Q=-1`$ + Riesel LLR |
| **Mirror `+1` (MacBook redisc.)** | `a=2105, b=815, c=1290` | **634** | `(3, 5)` | `1` | `[+1,-1,+1] -> [+1,+1,-1]` | Cubic-Band BLS3 + Proth |
| **Mirror `-1` (NEW MacBook)** | **`a=1597, b=725, c=872`** | **482** | **`(5, 3)`** | `1` | `[+1,-1,+1] -> [+1,+1,-1]` | Bilateral Morrison $`Q=-1`$ + Riesel LLR |
| **Mirror `-1` (NEW Sandbox)** | **`a=1369, b=644, c=725`** | **413** | **`(1, 4)`** | `1` | `[+1,+1,-1] -> [+1,-1,+1]` | Bilateral Morrison $`Q=-1`$ + Riesel LLR |
| Mirror `+1` (MacBook redisc.) | `a=1233, b=583, c=650` | 372 | `(3, 5)` | `1` | `[+1,-1,+1] -> [+1,+1,-1]` | Cubic-Band BLS3 + Proth |
| Mirror `-1` (double-split $`K`$!) | `a=390, b=151, c=239` | 118 | `(7, 5)` | **`2`** | **`[+1,+1,+1] -> [+1,+1,+1]`** | Bilateral Morrison $`Q=-1`$ + Riesel LLR |
| Mirror `+1` (BLS3 + Proth) | `a=357, b=134, c=223` | 108 | `(5, 3)` | `1` | `[+1,+1,-1] -> [+1,-1,+1]` | Cubic-Band BLS3 + Proth |
| Mersenne $`\mathbb{Z}_3^-`$ braids | `(10,86,32)`, `(28,40,40)`, `(24,36,44)` | 39, 33, 32 | Complete $`n+1`$ | — | All 9 rotations proven | 100% BLS $`(n+1)`$ Lucas (zero PRP) |
| **Inter-floor `shifted-v4` ($`\Delta=2`$)** | **`a=47, b=17, c=30/31`** | **15** | **`(3,5,3,3)`** | **`3`** | `3/4` vertices of $`\mathcal{F}_2`$ | BLS3+Proth+Morr.+LLR (unique in $`a \le 5000`$, 404.5s) |
| Inter-floor `shifted-v4` ($`\Delta=3`$) | `a in [10, 5000]` | 0 hits | 3,298 surv. | — | Exhaustive C99 (547.9s) | C99 sieve $`p \le 300\mathrm{k}`$ ([`shifted_v4_d3_5000.json`](shifted_v4_d3_5000.json)) |
| Layer-2 $`V_4`$-$`w_4`$ census | `a in [5, 64]` | 2–8 | 7 quartets | all $`a \le 25`$ | `0` new in `[26, 64]` | Trial/Proth/LLR (915 short-circuits skipped) |

---

## One-Command Verification & Hunting

Zero external Python dependencies required (optional `gmpy2` accelerates large prime proofs by 30–100×; embedded C99 `-O3` sieve compiles automatically via `gcc`/`clang`):

```bash
# 1. Run full 32/32 Zero-RNG self-test suite (incl. 8/8 forged-certificate rejections)
python3 platonic_mirror_omni_v2_3.py --self-test

# 2. Verify the master 14-theorem certificate field-by-field
python3 platonic_mirror_omni_v2_3.py --verify-cert proof_certificate_platonic_mirror_omni_v2_3.json

# 3. One-command full suite: prove all 14 theorems + live C99 mirror/P_23/V4-w4 hunt (~6–10s)
python3 platonic_mirror_omni_v2_3.py

# 4. Deep record hunt (bilateral mirrors up to a=1800, P_23 c<=3500, V4-w4 a<=64)
python3 platonic_mirror_omni_v2_3.py --deep

# 5. Targeted bilateral mirror sniper (e.g., 700-1000+ digits in bowl -1 or +1)
python3 platonic_mirror_omni_v2_3.py --hunt-mirror -1 --a-start 3400 --a-end 2200 --sieve-limit 300000 --max-hits 1

# 6. Exhaustive inter-floor shifted double-mirror quartet scan (Delta=2 or Delta=3)
python3 platonic_mirror_omni_v2_3.py --hunt-shifted-v4 2 --a-start 5000 --a-end 10 --sieve-limit 300000 --max-hits 0

# 7. Standalone Cuboctahedral M=24 (6+12=18 orbits) & 3D Galois Cube Hunter (12/12 self-tests + 18/18 archive verifier)
python3 hunt_cubocta_orbit24.py --self-test
python3 hunt_cubocta_orbit24.py --verify-archive cubocta_orbit24_18of18_proven.json
```

---

## Cryptographic SHA-256 Provenance Ledger

```text
proof_certificate_platonic_mirror_omni_v2_3.json (14 Thms)  : 5324a814b3c64d725771a43e725bfb589d319f51b94a255270515ef973f3d733
cubocta_orbit24_18of18_proven.json (18/18 orbits, 0 PRP)    : 62b4bff143f6f62fe91204b856e9825f585749c66df6986c6af255396f3545c9
icosa_cubes_k2000.json (18 exact 8-prime 3D Galois cubes)   : 8c2a8232ecd305e3c020f06094958a39c0ed1802216e5217cd715fe148f5fd11
eq_cube_a21.json (a=21 pure-binary 8/8 equatorial cube)     : 9fe0b8f47b3124868cbe5c3f87ba67b0919056d4477174ecb433d71e79c9f063
shifted_v4_d2_5000.json | (47, 17, Delta=2) [15d, <=5000]   : 014f9901e7a0a4cf6e8851240ae57c824a16b3ba8c191a63055e3e3d528e7198
cert_v2_mac.json (MacBook Pro v2.0 10-Thm run)              : d6e070013c6a71d49b1d1bce18db404ead4bf8a9f8b1c50b483ff15959346efb
hunt_deep_mac.json (MacBook Pro deep archive, 405.84 s)     : ba475f819c3d95af42c71a28cdb56804b3d535a2691036809cffe2d4c5b8c685
Mirror -1 | (2176, 761, w=(12, 3)) [656d]                   : e0a1336215e1805c176a10fee2cf27d4f4366484a6df5de0301f2852bda6b628
Mirror +1 | (2105, 815, w=(3, 5))  [634d]                   : d782a00cb43239d580738e4bc3b5205cac8a9355c34476be3c05dd268d14b667
Mirror -1 | (1597, 725, w=(5, 3))  [482d, NEW]              : 9abcaee15ee7093cc55b98a25a73ddeb5d86d34e73730845c4a14050469de522
Mirror -1 | (1369, 644, w=(1, 4))  [413d, NEW]              : 5ee6894aba2d2ba7abf799d85c88acca2c05baa3d5f78fa68929b55a1b3c4fde
Mirror +1 | (1233, 583, w=(3, 5))  [372d]                   : 61419c428fabdd21a3f15fb3a2c24230565379da2389ad9c06c73b51f7ce457b
P_23(2102) | a=4227, b=2125, w=3   [1,273d Proth]           : 332cb780f5b7d4341a94bfb5fba6d86f5d7bf4ae68876e112eeb188eb5f5ac4a
```

## Directory Contents

```text
platonic_mirror_addendum/
├── README.md                                          # This file
├── platonic_mirror_omni_v2_3.py                       # Standalone 14-theorem Zero-RNG C99/Python engine (32/32 tests)
├── proof_certificate_platonic_mirror_omni_v2_3.json   # Master 14-theorem JSON certificate (Logvinovich & Perez)
├── platonic_mirror_bicone_addendum_v2_3.pdf           # Full 12-page addendum monograph (pdfLaTeX)
├── platonic_mirror_bicone_addendum_v2_3.tex           # Complete reproducible LaTeX source
├── cert_v2_mac.json                                   # MacBook Pro v2.0 10-theorem run receipt
├── hunt_deep_mac.json                                 # MacBook Pro deep hunt archive (482d -1, 372d +1, P_23, V4-w4)
├── record_minus_high.json                             # MacBook Pro 656d (-1) receipt
├── record_plus_high.json                              # MacBook Pro 634d (+1) receipt
├── fresh_mirror_minus_record.json                     # New 413d (-1) bilateral mirror receipt (a=1369, b=644)
├── hunt_cubocta_orbit24.py                             # Standalone C99/MP Cubocta-24 (18 orbits) & 3D Cube Hunter (12/12 tests)
├── cubocta_orbit24_18of18_proven.json                  # Complete 18/18 (6+12) deterministically proven orbit census (0 PRP)
├── icosa_cubes_k2000.json                              # 18 exact 8-prime 3D Galois cubes via +-60k reflection (|k|<=2000)
├── eq_cube_a21.json                                    # Pure-binary a=21 8/8 equatorial anti-palindrome cube (21 prime pairs)
├── shifted_v4_d2_5000.json                            # MacBook Pro exhaustive Delta=2 shifted-v4 scan (a<=5000: unique 15d (47,17))
├── shifted_v4_d3_5000.json                            # MacBook Pro exhaustive Delta=3 shifted-v4 scan (a<=5000: 0 hits)
└── platonic_mirror_hunt_results_v2.json               # Standard one-command live hunt archive
```

## License

Released under the [MIT License](../LICENSE) — Open Science, Zero-RNG, 100% Deterministic Verification.
