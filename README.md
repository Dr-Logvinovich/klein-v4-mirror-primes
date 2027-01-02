# Bilateral Klein $`V_4`$ Sparse Binary Prime Architectures (`v2.0-OMNI`)

[![Zero-RNG Deterministic Verification](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/actions/workflows/verify_pr.yml/badge.svg)](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/actions/workflows/verify_pr.yml)
[![Live 3D Studio](https://img.shields.io/badge/Live%203D%20Studio-Kronecker%20Crystal%20v2.3.2-00b8a9.svg)](https://dr-logvinovich.github.io/klein-v4-mirror-primes/platonic_mirror_bicone_prime_studio_v2_3_2.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v2.0--OMNI-183e6c.svg)](Logvinovich_Perez_Klein_V4_OMNI_v2_0.pdf)
[![Addendum v2.3](https://img.shields.io/badge/Addendum-v2.3%20Platonic%20Mirror--Bicone-6b21a8.svg)](platonic_mirror_addendum/platonic_mirror_bicone_addendum_v2_3.pdf)
[![Engine](https://img.shields.io/badge/Engine-v5.2.1--OMNI--HARDENED-0f766e.svg)](bilateral_mirror_hunter_v5_2_1_omni.py)
[![Zero-RNG](https://img.shields.io/badge/Audit-AST%20Zero--RNG%2085%2F85%20PASS-2e7d32.svg)](bilateral_mirror_hunter_v5_2_1_omni.py)
[![Flagship](https://img.shields.io/badge/Flagship-2%2C007%20Digits%20(2%5E6665)-a81c30.svg)](records/verified_registry_v2_0.json)
[![OEIS A080790](https://img.shields.io/badge/OEIS-A080790%20%7C%20A002487-b45309.svg)](https://oeis.org/A080790)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Dr-Logvinovich/klein-v4-mirror-primes/blob/main/Klein_V4_Omni_World_Hunt.ipynb)

### Cubic-Band Primality Certificates, Six Covering-System Dead-Floor Theorems, 2-Adic Shielding Obstructions, and Carry-Free Goldbach Decompositions up to 2,007 Decimal Digits

**Authors:**
* **Victor Logvinovich** ([ORCID 0009-0007-2040-6955](https://orcid.org/0009-0007-2040-6955) · [GitHub](https://github.com/Dr-Logvinovich/)) — Master of Physical and Mathematical Sciences, Researcher in Pedagogical Sciences (Mathematics), Kobrin, Belarus.
* **Jean-Claude Perez** ([ORCID 0000-0001-6446-2042](https://orcid.org/0000-0001-6446-2042)) — PhD in Mathematics and Computer Science, Retired IBM European AI Research Centre, Montpellier; Luc Montagnier Foundation, France.

> **Interactive 3D Visualization (GitHub Pages):** [**Launch Platonic Mirror-Bicone & Kronecker Crystal Prime Studio `v2.3.2`**](https://dr-logvinovich.github.io/klein-v4-mirror-primes/platonic_mirror_bicone_prime_studio_v2_3_2.html) *(Zero-RNG · EN/RU · 20/20 In-Browser Self-Test)*  
> **Full Monograph (15 pp., Release `v2.0-OMNI`):** [`Logvinovich_Perez_Klein_V4_OMNI_v2_0.pdf`](Logvinovich_Perez_Klein_V4_OMNI_v2_0.pdf) · **LaTeX Source:** [`Logvinovich_Perez_Klein_V4_OMNI_v2_0.tex`](Logvinovich_Perez_Klein_V4_OMNI_v2_0.tex)  
> **Platonic Mirror-Bicone Addendum (12 pp., Release `v2.3`):** [`platonic_mirror_addendum/platonic_mirror_bicone_addendum_v2_3.pdf`](platonic_mirror_addendum/platonic_mirror_bicone_addendum_v2_3.pdf) · **Engine:** [`platonic_mirror_omni_v2_3.py`](platonic_mirror_addendum/platonic_mirror_omni_v2_3.py) · **Docs:** [`platonic_mirror_addendum/README.md`](platonic_mirror_addendum/README.md)  
> **Open Distributed Hunt Board:** [`SECTOR_REGISTRY.md`](SECTOR_REGISTRY.md) · **Legacy `v1.3` Archive:** [Release `v1.0.0`](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/releases/tag/v1.0.0) · **OEIS:** [`A080790`](https://oeis.org/A080790) · [`A002487`](https://oeis.org/A002487)

---

## Interactive 3D Visualization Studio (`v2.3.2`, Zero-RNG)

[![Platonic Mirror-Bicone & Kronecker Crystal Prime Studio v2.3.2](platonic_mirror_addendum/scren_prime.png)](https://dr-logvinovich.github.io/klein-v4-mirror-primes/platonic_mirror_bicone_prime_studio_v2_3_2.html)

**[▶ Open Live 3D Studio in Browser (GitHub Pages)](https://dr-logvinovich.github.io/klein-v4-mirror-primes/platonic_mirror_bicone_prime_studio_v2_3_2.html)** · **Source:** [`platonic_mirror_bicone_prime_studio_v2_3_2.html`](platonic_mirror_bicone_prime_studio_v2_3_2.html)

A standalone, zero-dependency HTML5/Canvas interactive laboratory that runs **100% deterministically in the browser** (with a runtime `Math.random` guard and synchronous FIPS 180-4 SHA-256 verification) to explore all 14 Level-A theorems of Release `v2.3.2`:

* **Tab I — 3D Kronecker Crystal & 8-Prime Galois Cubes:** Interactive 3D orbit viewer of the 27-point Kronecker crystal $(1+2)^3 = 1+6+12+8$ over $\mathbb{Z}/120\mathbb{Z}$ (with 21-point real-$K$ filter, 12-node cuboctahedron core, and piercing Mirror-Bicone bowls), all **18 exact 8-prime 3D Galois cubes** ($\sum \mathrm{Frob}_K = (0,0,0)$), the iconic $V_4$ quartet $(19,9)$, pure-binary 8/8 equatorial cubes ($a=19, 21$), the shifted $\Delta=2$ collision $(47,17)$, and the 118-digit double completely-split flagship $(390,151)$ — paired with live binary bit-mirror anatomy.
* **Tab II — Cubocta-24 (`18/18`) & Möbius Dominance:** Step-by-step interactive $24\times 24$ torus lift ($12 \to 48 \to 36 = 12 \oplus 24$) with clickable proven orbits, plus a live Möbius chord diagram ($\sigma(u) = -1/(u+1)$ vs. $\tau(u) = 1/(2u-1)$) and dominance spectrum across all 93 odd primes $5 \le p \le 499$.
* **Tab III — Platonic $S_M(k)$, Lichtenberg Bridge & Live Prover:** Interactive modular cyclic survival charts ($M \in \{3, 4, 5, 7, 17\}$, sharp $2M+1$ drop & $(M-2)/(2M)$ asymptote), Perez Difference Triangle $\to$ Lichtenberg `A000975` / Mod-3 Bicone wave toggle, and live `BigInt` pair/boundary-flip + unbounded `Uint8Array` BFS $w(p)$ calculators.
* **Tab IV — `20/20` Zero-RNG Self-Test & Epistemic Firewall:** Live browser audit ledger with SHA-256 seal, 3-tier epistemic classification (`Level A / B / O`), **5-Act Auto-Demo Tour**, **EN / RU** bilingual switch, and one-click **PNG (1400×840) / JSON** export.

---

## Why This Matters

For generic multi-thousand-digit primes, bit reversal, complementation, or carry-free Goldbach reflection destroys known factorizations of $`N \pm 1`$, forcing probabilistic tests (Miller–Rabin / Baillie–PSW) or heavy ECPP proofs.

By acting with the **Klein four-group** $`V_4 = \langle \mathrm{rev}_{a+1}, \mathrm{comp}_{a+1} \rangle`$ on each $`(a+1)`$-bit odd dyadic floor $`\mathcal{O}_{a+1} \subset (2^a, 2^{a+1})`$ ($`1 \le b \lt a/2`$, $`c = a - b`$) and coupling it with twin shifts, Cunningham shifts, and the unique carry-free XOR hypercube $`p + q = 2^k`$ ($`p \mathbin{\&} q = 1`$), we unify **14 deterministic sparse binary prime modes** under a single **cubic-band proof engine** ($`F = 2^b \gt N^{1/3}`$):

```text
     N+ / T+ (wt = 3)               rev_(a+1)              R+ (Proth +1)
  2^a + 2^b + 1  [Pocklington]  <--------------->   (2^b + 1) * 2^(a-b) + 1
         ^           \                               /           ^
         | comp_(a+1)  \   antisense+ / antisense- /             | goldbach
         | 3*2^a - n     \         (diagonal)    /               | R+ + R- = 3*2^a
         v                 \                   /                 v
     N- / U- (1 zero)               rev_(a+1)              R- (Riesel -1)
  2^(a+1) - 2^b - 1 [Morrison]  <--------------->   (2^(b+1) - 1) * 2^(a-b) - 1

  + Twin shifts:       T- = 2^a + 2^b - 1,   U+ = 2^(a+1) - 2^b + 1   (twin±, twin-v4)
  + Cunningham shifts: N±(a+j, b+j)  [2N- + 1, 2N+ - 1]               (cc1, cc2, sg-mirror, bitwin)
  + Carry-Free 2^k:    p = 2^a + 2^b + 1,  q = 2^k - p  (p & q = 1)   (goldbach-2k)
```

Because $`F = 2^b`$ is a **pure power of two**, every prime divisor $`r \mid N`$ is forced into $`r \equiv 1 \pmod F`$ (Euler–Jacobi) or $`r \equiv \left(\frac{\Delta}{r}\right) \pmod F`$ (Morrison $`Q = -1`$) with **zero GCD checks and zero lower-index checks**, ruling out 2-factor and 3-factor composites algebraically inside the cubic band. Every discovery collapses to a **4- or 5-integer certificate** independently verifiable in seconds using **only the Python 3 standard library**.

---

## Release `v2.0-OMNI` Proven Milestones (Level A — Zero Free Parameters)

| Component | Scope / Bound | Verified Result & Provenance |
| :--- | :--- | :--- |
| **Exact Theory (Level A)** | 11 Theorems & Props. | 5 cubic-band proofs ($`N_+, U_+, N_-, T_-, q`$), 6 dead-floor covering theorems, 2-adic shielding obstruction, Stern–Goldbach XOR-hypercube bijection (`A002487`), Unconditional Fermat $`k = 2^m \ge 8`$ impossibility, Mod-4 lock, Ramanujan–Nagell guard ($`4D + 1 \ne \square`$) |
| **2,007-Digit Flagship** | `goldbach-2k` $`2^{6665}`$ | **6,665 bits / 2,007 digits** — carry-free Goldbach $`2^{6665} = (2^{6581} + 2^{2724} + 1) + q`$, 5-integer cert `(6665, 6581, 2724, 7, 1)` |
| **Multi-1000d OMNI Suite** | 18 Proven Certificates | `1,547d` `antisense+`, `1,293d` `cc2`, `1,292d` `cc1` (SG), `1,117d` `-1`, `1,038d` `twin-`, `1,007d` `goldbach-2k`, `797d` `+1` + 11 legacy/smaller records |
| **Mirror & Legacy Closure** | $`+1 \le 6000`$, $`-1 \le 6500`$ | 100% end-to-end SHA-256 coverage (legacy `P-01`, `M-01`, and `V4-01` re-verified under `v5.2.1`); $`V_4`$ quartet $`(19, 9)`$ unique to $`a = 10{,}000`$ (`7d74390e...`) |
| **Rare 3–4-Prime Ceilings** | $`a \le 3000\text{--}5000`$ | Exhaustive 0-hit bilateral-band proofs: `twin-v4` ($`5000`$), `bitwin` ($`5000`$), `sg-mirror` ($`4000`$), `cc1`/`cc2` $`L=3`$ ($`3000`$) |
| **1D Near-Palindrome Rays** | $`b \le 15{,}000`$ ($`a \le 30{,}002`$) | Exhaustive scan **>9,032 decimal digits** along $`a = 2b + \delta`$ ($`\delta \in \{1, 2\}`$) via C99 Quadratic-BSGS; confirms $`(19, 9)`$ & $`(8, 3)`$ largest (HL tail $`\lt 6.92 \times 10^{-4}`$) |
| **Hardened Suite** | `v5.2.1` + `Ray v1.3` | 14-mode unified C99/GMP sieve (`< 5 MB` RAM/worker), hardened AST Zero-RNG firewall, lossless `--resume`, **41/41** self-tests |

---

## Complete 14-Mode Sparse Binary Taxonomy

| Mode | Prime Tuple | Deterministic Cubic Band | Proof Method | Dead-Floor Law | Level |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **`+1`** | $`(N_+, R_+)`$ | $`2b + 1 \le a \le 3b`$ | Proth + Pocklington | **25.00%** ($`4 \mid a`$) | A |
| **`-1`** | $`(N_-, R_-)`$ | $`2b + 1 \le a \le 3b - 2`$ ($`b \ge 3`$) | Riesel LLR + Morrison | 0% obs. ($`M \le 2520`$) | B |
| **`v4`** | $`(N_+, R_+, N_-, R_-)`$ | Full triangle (det. in band) | All 4 deterministic | **61.11%** ($`22/36 \bmod 36`$) | A |
| **`antisense+`** | $`(N_+, R_-)`$ | $`2b + 1 \le a \le 3b`$ | Pocklington + Riesel LLR | 0% obs. ($`M \le 2520`$) | B |
| **`antisense-`** | $`(N_-, R_+)`$ | $`2b + 1 \le a \le 3b - 2`$ ($`b \ge 3`$) | Morrison + Proth | 0% obs. ($`M \le 2520`$) | B |
| **`goldbach`** | $`(R_+, R_-)`$, sum $`3 \cdot 2^a`$ | **Full triangle** $`1 \le b \lt a/2`$ | Proth + Riesel LLR | **8.33%** ($`a \equiv 2 \pmod{12}`$) | A |
| **`goldbach-2k`** | $`(p, q)`$, $`p+q=2^k`$, $`p \mathbin{\&} q = 1`$ | $`2b + 1 \le a \lt k \le 3b - 1`$ ($`b \ge 3`$) | Pock. + Morr. + $`4D+1 \ne \square`$ | All $`k = 2^m \ge 8`$ dead; **37.5%** $`(k,a)`$ | A |
| **`twin-`** | $`(U_-, U_+)`$ | $`2b + 1 \le a \le 3b - 2`$ ($`b \ge 3`$) | Morrison + Pocklington | 0% obs. + $`a \not\equiv b \pmod 2`$ | B |
| **`twin+`** | $`(T_-, T_+)`$ | $`2b + 2 \le a \le 3b - 1`$ ($`b \ge 3`$) | Morrison + Pocklington | **16.67%** ($`a \equiv 2 \pmod 6`$) | A |
| **`twin-v4`** | $`(T_-, T_+, U_-, U_+)`$ | $`2b + 2 \le a \le 3b - 2`$ ($`b \ge 3`$) | All 4 deterministic | **16.67%** ($`a \equiv 2 \pmod 6`$) | A |
| **`cc1`** | $`N_-(a+j, b+j)_{j=0}^{L-1}`$ | $`2b + L \le a \le 3b - 2`$ ($`b \ge 3`$) | Morrison chain | 0% obs. (immune to 3) | B |
| **`cc2`** | $`N_+(a+j, b+j)_{j=0}^{L-1}`$ | $`2b + L \le a \le 3b`$ | Pocklington chain | **33.33%** ($`3 \bmod 4 \lor 10 \bmod 12`$) | A |
| **`sg-mirror`** | $`(N_-, 2N_- + 1, R_-)`$ | $`2b + 2 \le a \le 3b - 2`$ ($`b \ge 3`$) | Morrison + Riesel LLR | **25.00%** ($`a \equiv 1 \pmod 4`$) | A |
| **`bitwin`** | $`(U_-(a+j,b+j), U_+)_{j=0}^{L-1}`$ | $`2b + L \le a \le 3b - 2`$ ($`b \ge 3`$) | Morrison + Pock. chain | 0% obs. + $`a \not\equiv b \pmod 2`$ | B |

---

## Flagship Discoveries (100% Deterministically Proven)

### 1. Carry-Free Goldbach on $`2^{6665}`$ (`goldbach-2k`) — 6,665 bits / 2,007 decimal digits
* **5-Integer Certificate:** `(k = 6665, a = 6581, b = 2724, w_p = 7, P_q = 1)` · **Band:** $`5449 \le 6581 \lt 6665 \le 8171`$
* **Exact Carry-Free Decomposition ($`p + q = 2^{6665}`$, $`p \mathbin{\&} q = 1`$):**
  * $`p = 2^{6581} + 2^{2724} + 1 =`$ `119784731756492881215722...61482073920994541569` (**1,982 digits**)
  * $`q = 2^{6665} - p =`$ `231697368025658649301248...37901506636534513663` (**2,007 digits**)
* **Proof Law:** Pocklington + Morrison ($`Q = -1`$) + Ramanujan–Nagell Guard ($`4D + 1 \ne \square`$) · **SHA-256:** `312d7ade824ed91cbecbbc930d24675088f781187423902cce1969b7f642329b`

### 2. Antisense Diagonal Flagship (`antisense+`) — 5,140 bits / 1,547–1,548 decimal digits
* **4-Integer Certificate:** `(a = 5139, b = 2161, w_N = 3, P_R = 5)`
* **Primes:** $`N_+ = 2^{5139} + 2^{2161} + 1 =`$ `984345855783...19942583701172387841` (1,547d) and $`R_- = (2^{2162}-1)2^{2978}-1 =`$ `196869171156...11547584032886751231` (1,548d)
* **SHA-256:** `67d88d2a41d6109463a0e398619de9c72b81874700c9a921422e8ca8a6171ea9`

### 3. Multi-1000-Digit Cunningham, Mirror, Twin & Goldbach Flagships
* **`cc2` ($`L = 2`$):** `(a = 4293, b = 1590, wits = [5, 5])` — **1,293 digits** · `b411482c5c240042...`
* **`cc1` ($`L = 2`$, Sophie Germain):** `(a = 4288, b = 1463, wits = [1, 1])` — **1,292 digits** · `876a27dc381a5528...`
* **Mode `-1` Binary Emirp:** `(a = 3707, b = 1338, P_N = 8, P_R = 3)` — **1,117 digits** (largest bilateral `-1` up to $`a = 6500`$) · `9bb13f97ecdb345e...`
* **`twin-` Sparse Twins:** `(a = 3445, b = 1596, P_U- = 1, w_U+ = 19)` — **1,038 digits** · `3f9032ad147439cb...`
* **`goldbach-2k` ($`2^{3345}`$):** `(k = 3345, a = 2426, b = 1151, w_p = 5, P_q = 3)` — **1,007 digits** · `e389d014f13ea165...`
* **Mode `+1` Binary Emirp:** `(a = 2647, b = 910, w_N = 5, w_R = 3)` — **797 digits** (largest bilateral `+1` up to $`a = 6000`$) · `ea79ae12c5c50374...`

---

## Quick Start & Independent Zero-Dependency Verification

### 1. Clone the repository

```bash
git clone https://github.com/Dr-Logvinovich/klein-v4-mirror-primes.git
cd klein-v4-mirror-primes
```

### 2. Independently verify the flagships (Zero dependencies — Pure Python 3)

```bash
# 2,007-digit Carry-Free Goldbach Flagship on 2^6665 (~3.6s in pure Python)
python3 verify_omni_standalone.py goldbach-2k 6665 6581 2724 7 1

# 1,547-digit Antisense+ Flagship
python3 verify_omni_standalone.py antisense+ 5139 2161 3 5

# 1,117-digit Mode -1 Binary Mirror Prime Flagship (< 1s)
python3 verify_omni_standalone.py -1 3707 1338 8 3

# 1,038-digit Sparse Twin- Flagship
python3 verify_omni_standalone.py twin- 3445 1596 1 19

# 797-digit Mode +1 Binary Mirror Prime Flagship (~0.12s)
python3 verify_omni_standalone.py +1 2647 910 5 3
```

### 3. Install `gmpy2` (30x–100x GMP speedup) & run the full 41/41 Zero-RNG Self-Test Suite

```bash
pip install gmpy2
python3 bilateral_mirror_hunter_v5_2_1_omni.py --self-test   # 23/23 OMNI checks
python3 near_palindrome_ray_hunter.py --self-test            #  8/8 1D Ray checks
python3 verify_omni_standalone.py --self-test                # 10/10 Pure-Python checks
```

The startup suite enforces the **hardened AST Zero-RNG firewall** (blocking nested imports like `numpy.random`, `__import__`, `importlib`, `eval`, `exec`, `getattr`), compiles both embedded C99 engines (`-O3 -march=native`), verifies bit-exact `C99 == Python` equivalence across all 14 modes + 1D Quadratic-BSGS rays, tests the Ramanujan–Nagell pseudoprime blocker (`49,087 = 257 * 191` and `7,663 = 97 * 79`), verifies the Fermat $`k = 2^m \ge 8`$ theorem, and confirms `v1.3` SHA-256 backward compatibility.

---

## Record Hunt Commands (World Frontier — Ready to Claim!)

Every command enforces the AST Zero-RNG firewall at startup, auto-compiles the C99 sieve (`< 5 MB` RAM/worker), supports lossless SHA-256 config-fingerprinted `--resume`, and signs a cryptographic `--scan-cert`.

### 1. First 3,000+ Digit Carry-Free Goldbach on $`2^k`$ (Sector `G2K-3K`)

By Theorem 5.3, the expected number of deterministically proven `goldbach-2k` pairs per floor $`k`$ is **scale-invariant** ($`\Theta(1) \approx 0.145`$ per floor), making multi-thousand-digit proven records reachable on standard laptops or Colab:

```bash
python3 bilateral_mirror_hunter_v5_2_1_omni.py \
  --mode goldbach-2k --a-start 10030 --a-end 10000 \
  --sieve-limit 0 --max-hits 1 --resume \
  --out-json G2K-3K_hits.json --out-txt G2K-3K_hits.txt \
  --scan-cert G2K-3K_scan_cert.json
```

### 2. First 2,000+ Digit Bilateral Binary Mirror Prime (Mode `-1`, Sector `M-03`)

Scans immediately above our closed Mode `-1` ceiling $`a = 6500`$ (1,957–2,409 decimal digits, includes super-shielded floor $`a = 7919`$, 28 primes blocked):

```bash
python3 bilateral_mirror_hunter_v5_2_1_omni.py \
  --mode -1 --a-start 8000 --a-end 6501 \
  --sieve-limit 0 --chunk-size 64 --max-hits 1 --resume \
  --out-json M-03_hits.json --out-txt M-03_hits.txt \
  --scan-cert M-03_scan_cert.json
```

### 3. Super-Shielded Mode `-1` Sniper — 3,468 Digits (`a = 11519`, 6.47× Local Boost)

By Theorem 4.5 (2-Adic Shielding Obstruction), Mode `-1` simultaneously shields every prime with $`\mathrm{ord}_p(2) \mid (a + 1)`$, whereas Mode `+1` can **never** simultaneously shield 3 and 5.

| Floor $`a`$ | $`a + 1`$ | Digits | Score $`\mathfrak{S}_-(a)`$ | Boost vs. Avg ($`2.97`$) | Small Primes $`\le 200`$ Blocked |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `3707` *(flagship)* | $`3708 = 36 \cdot 103`$ | 1,117 | `6.43` | `2.17x` | 22 primes |
| `7919` *(Sector `M-03`)* | $`7920 = 2^4 \cdot 3^2 \cdot 5 \cdot 11`$ | 2,385 | `16.24` | `5.47x` | 28 primes |
| `9359` *(Sector `M-04`)* | $`9360 = 2^4 \cdot 3^2 \cdot 5 \cdot 13`$ | 2,818 | `14.49` | `4.88x` | 28 primes |
| `10799` *(Sector `M-05`)* | $`10800 = 2^4 \cdot 3^3 \cdot 5^2`$ | 3,252 | `16.10` | `5.42x` | 26 primes |
| **`11519`** *(Sector `M-05`)* | $`\mathbf{11520 = 2^8 \cdot 3^2 \cdot 5}`$ | **3,468** | **`19.21`** | **`6.47x`** | **29 primes** |
| `15119` | $`15120 = 2^4 \cdot 3^3 \cdot 5 \cdot 7`$ | 4,552 | `16.68` | `5.62x` | 29 primes |

```bash
# Single-floor sniper on #1 super-shielded floor a = 11519 (3,468 digits)
python3 bilateral_mirror_hunter_v5_2_1_omni.py \
  --mode -1 --a-start 11519 --a-end 11519 \
  --sieve-limit 4000000 --max-hits 0 \
  --out-json floor_11519_hits.json --out-txt floor_11519_hits.txt

# Or sweep all resonant floors (a+1) == 0 mod 360 from 12000 down to 6501
python3 bilateral_mirror_hunter_v5_2_1_omni.py \
  --mode -1 --a-start 12000 --a-end 6501 \
  --resonant-mod 360 --sieve-limit 0 --chunk-size 64 --max-hits 1 --resume
```

### 4. Push 1D Near-Palindrome Rays Past 15,000 Digits (Sector `RAY-02`)

```bash
python3 near_palindrome_ray_hunter.py \
  --ray all --b-min 15001 --b-max 25000 \
  --sieve-limit 2000000 --out-json RAY-02_25000.json
```

### 5. Push Klein $`V_4`$ Quartet Uniqueness Past $`2^{15001}`$ (Sector `V4-02`) & Overnight `nohup`

```bash
nohup python3 bilateral_mirror_hunter_v5_2_1_omni.py \
  --mode v4 --a-start 15000 --a-end 10001 \
  --sieve-limit 0 --chunk-size 64 --max-hits 0 --resume --bar-style line \
  --out-json V4-02_hits.json --out-txt V4-02_hits.txt \
  --scan-cert V4-02_scan_cert.json > V4-02.log 2>&1 &
tail -f V4-02.log
```

### 6. One-Click Cloud Hunt (Google Colab)

Click **Open In Colab** at the top (or open [`Klein_V4_Omni_World_Hunt.ipynb`](Klein_V4_Omni_World_Hunt.ipynb)) to run any of the 14 OMNI modes or 1D rays in the browser with automatic `gmpy2` setup, C99 compilation, and signed certificate download.

---

## Complete CLI Reference

### Utility & Verification Commands (`bilateral_mirror_hunter_v5_2_1_omni.py`)

```bash
# Run 23/23 AST Zero-RNG & C99-OMNI self-tests
python3 bilateral_mirror_hunter_v5_2_1_omni.py --self-test

# Independently verify a 5-integer Carry-Free Goldbach 2^k certificate
python3 bilateral_mirror_hunter_v5_2_1_omni.py --verify-g2k 6665 6581 2724 7 1

# Independently verify a 4-integer 2D certificate (+1, -1, antisense+, antisense-, goldbach, twin+, twin-)
python3 bilateral_mirror_hunter_v5_2_1_omni.py --verify-cert -1 3707 1338 8 3

# Rank top super-shielded Mode -1 resonant floors in [A_MIN, A_MAX]
python3 bilateral_mirror_hunter_v5_2_1_omni.py --list-resonant 6500 16000

# Run exact finite-modulus 2D/3D torus covering census for any of the 14 modes
python3 bilateral_mirror_hunter_v5_2_1_omni.py --torus-census goldbach-2k

# Export C99-sieved Proth/Riesel candidates in GWNUM-ready ABC format (PRST/LLR2/PFGW)
python3 bilateral_mirror_hunter_v5_2_1_omni.py --mode goldbach --a-start 7000 --a-end 6500 --export-abcd gb_7000.abc

# Export LaTeX table from any verified JSON archive (supports all 14 modes)
python3 bilateral_mirror_hunter_v5_2_1_omni.py --export-latex records/verified_registry_v2_0.json
```

### Search Flags (`bilateral_mirror_hunter_v5_2_1_omni.py` & `near_palindrome_ray_hunter.py`)

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--mode` | `-1` | Any of the 14 modes: `+1`, `-1`, `v4`, `antisense+`, `antisense-`, `goldbach`, `goldbach-2k`, `twin-`, `twin+`, `twin-v4`, `cc1`, `cc2`, `sg-mirror`, `bitwin` |
| `--chain-len INT` | `2` | Chain length $`L`$ for `cc1`, `cc2` ($`L=2`$ Sophie Germain), and `bitwin` ($`L=2 \to 4`$ primes) |
| `--a-start INT` / `--a-end INT` | — | Top / bottom floor exponent $`a`$ (or $`k`$ in `goldbach-2k`, descends from `--a-start` to `--a-end`) |
| `--sieve-limit INT` | `0` | Odd prime cutoff $`S`$ for C99 sieve (`0` = auto-tuned optimal limit) |
| `--chunk-size INT` / `--micro-batch INT` | `64` / `0` | Floors per C99 batch / surviving pairs per worker micro-batch (`0` = auto) |
| `--workers INT` | CPU count | Parallel GMP worker processes |
| `--max-hits INT` | `1` | Stop cleanly after $`N`$ hits (`0` = exhaustive scan of the full interval) |
| `--full-triangle` | off | Scan full triangle ($`1 \le b \lt a/2`$ for 2D modes; $`1 \le b \lt a \lt k`$ for `goldbach-2k`) |
| `--resonant-mod INT` | `1` | Mode `-1` super-shielded filter: scan only floors with $`(a + 1) \equiv 0 \pmod M`$ |
| `--resume` | off | Lossless crash-safe chunk checkpointing with SHA-256 config fingerprinting |
| `--bar-style {cr,line}` / `--no-c` | `cr` / off | Terminal progress bar vs. `nohup` log lines; `--no-c` forces pure-Python fallback |
| `--out-json` / `--out-txt` / `--scan-cert` | — | Output paths for verified hit archives and signed SHA-256 scan certificate |
| `near_palindrome_ray_hunter.py` | `--ray all` | `--ray {all,plus1,minus1,minus2,v4}`, `--b-min`, `--b-max` (default `15000`), `--sieve-limit`, `--out-json`, `--self-test` |

---

## Verified 18-Entry Proven Registry (`records/verified_registry_v2_0.json`)

Every record below is **100% deterministically proven** inside its cubic band (sorted by decimal digits):

| Mode | Key Params | Bits | Digits | Cert / Wits | Proof Method | SHA-256 Prefix |
| :---: | :--- | ---: | ---: | :---: | :--- | :--- |
| **`goldbach-2k`** | **`k=6665, a=6581, b=2724`** | **6,665** | **2,007** | **`(7, 1)`** | Pock. + Morr. + $`4D+1 \ne \square`$ | `312d7ade824ed91c...` |
| **`antisense+`** | **`a=5139, b=2161`** | **5,140** | **1,547** | **`(3, 5)`** | Pocklington + Riesel LLR | `67d88d2a41d61094...` |
| **`cc2` ($`L=2`$)** | **`a=4293, b=1590`** | **4,294** | **1,293** | **`[5, 5]`** | Bilateral Pocklington chain | `b411482c5c240042...` |
| **`cc1` ($`L=2`$, SG)** | **`a=4288, b=1463`** | **4,289** | **1,292** | **`[1, 1]`** | Bilateral Morrison chain | `876a27dc381a5528...` |
| **`-1`** | **`a=3707, b=1338`** | **3,708** | **1,117** | **`(8, 3)`** | Riesel LLR + Morrison | `9bb13f97ecdb345e...` |
| **`twin-`** | **`a=3445, b=1596`** | **3,446** | **1,038** | **`(1, 19)`** | Morrison + Pocklington | `3f9032ad147439cb...` |
| **`goldbach-2k`** | **`k=3345, a=2426, b=1151`** | **3,345** | **1,007** | **`(5, 3)`** | Pock. + Morr. + $`4D+1 \ne \square`$ | `e389d014f13ea165...` |
| **`+1`** | **`a=2647, b=910`** | **2,648** | **797** | **`(5, 3)`** | Proth + Pocklington | `ea79ae12c5c50374...` |
| `-1` | `a=2176, b=761` | 2,177 | 656 | `(12, 3)` | Riesel LLR + Morrison | `950df28546b93dd7...` |
| `+1` | `a=2105, b=815` | 2,106 | 634 | `(3, 5)` | Proth + Pocklington | `e38f076f13738fdf...` |
| `+1` | `a=1233, b=583` | 1,234 | 372 | `(3, 5)` | Proth + Pocklington | `454f658d52d6aefe...` |
| `+1` | `a=1123, b=514` | 1,124 | 339 | `(5, 3)` | Proth + Pocklington | `37cd2ddf856fb095...` |
| `-1` | `a=755, b=327` | 756 | 228 | `(1, 9)` | Riesel LLR + Morrison | `9317070de105da7a...` |
| `-1` | `a=463, b=170` | 464 | 140 | `(7, 3)` | Riesel LLR + Morrison | `ff163c6bc77a7eb2...` |
| `-1` | `a=390, b=151` | 391 | 118 | `(7, 5)` | Riesel LLR + Morrison | `03dc2979c662e3c1...` |
| `goldbach-2k` | `k=142, a=141, b=51` | 142 | 43 | `(3, 1)` | Pock. + Morr. + $`4D+1 \ne \square`$ | `8caca5cf9720ce0e...` |
| `-1` ($`V_4`$) | `a=19, b=9` | 20 | 7 | `(1, 5)` | Riesel LLR + Morrison | `8ddf70bf1b43a46b...` |
| `+1` ($`V_4`$) | `a=19, b=9` | 20 | 6 | `(3, 5)` | Proth + Pocklington | `595e4ecf75f77147...` |

<details>
<summary><b>Click to expand full 64-character SHA-256 provenance ledger (all 18 proven records)</b></summary>

```text
goldbach-2k | (6665, 6581, 2724, 7, 1)  [2,007d] : 312d7ade824ed91cbecbbc930d24675088f781187423902cce1969b7f642329b
antisense+  | (5139, 2161, 3, 5)        [1,547d] : 67d88d2a41d6109463a0e398619de9c72b81874700c9a921422e8ca8a6171ea9
cc2 (L=2)   | (4293, 1590, [5, 5])      [1,293d] : b411482c5c240042f92c85f871d5a44b6f8b056f91c7a291d626f19f42d2f350
cc1 (L=2)   | (4288, 1463, [1, 1])      [1,292d] : 876a27dc381a5528e5066f852b29f554875d5b234ace939c5b4afaf3ee9a24d1
-1          | (3707, 1338, 8, 3)        [1,117d] : 9bb13f97ecdb345e62cec7d057541286de01cdf1203b0b69baf01e542def99b3
twin-       | (3445, 1596, 1, 19)       [1,038d] : 3f9032ad147439cb1c71d49d82dda4300c4dae1b62e0107755ff5abc475714f7
goldbach-2k | (3345, 2426, 1151, 5, 3)  [1,007d] : e389d014f13ea165e078dbc4582c7af80022308a66587c0b60830664719e0a08
+1          | (2647,  910, 5, 3)        [  797d] : ea79ae12c5c50374a29533d5564065bdd321131f40078b2990cb2de5f64daa56
-1          | (2176,  761, 12, 3)       [  656d] : 950df28546b93dd7f7fc557c45566681809bfaae53fa7e267a0874ac890f3754
+1          | (2105,  815, 3, 5)        [  634d] : e38f076f13738fdfe6fe535f316d6f6f6c2f006d5fd724cce98725cf9ece4037
+1          | (1233,  583, 3, 5)        [  372d] : 454f658d52d6aefe58786266aa6262756e1b89cb55138aa583999bdcc7214be4
+1          | (1123,  514, 5, 3)        [  339d] : 37cd2ddf856fb09545c9940e3f6fb260994923287271d53dafb00cc809c0d0a1
-1          | ( 755,  327, 1, 9)        [  228d] : 9317070de105da7a1b3cccea9fc275710c4727b889b41643fb70beeea0c3c112
-1          | ( 463,  170, 7, 3)        [  140d] : ff163c6bc77a7eb200040a2eb097ca4b4f2fd8a9dd5233edf610f4d291cd57e1
-1          | ( 390,  151, 7, 5)        [  118d] : 03dc2979c662e3c1fcfac698a07d7e49e828d2da6cdaa9e7e7d5c32f19deab0c
goldbach-2k | ( 142,  141, 51, 3, 1)    [   43d] : 8caca5cf9720ce0e33edfb0d44c60c2b0449033465202453e90b4b8e2d7c5228
-1 (V4)     | (  19,    9, 1, 5)        [20b V4] : 8ddf70bf1b43a46bfab136378dc2f0455fcd181e8c7b9e0d396fc53febfbdb71
+1 (V4)     | (  19,    9, 3, 5)        [20b V4] : 595e4ecf75f77147110fb6a1fbb4adbc7b684451e14462bc2fc919f2dfb78c51
```

</details>

---

## Exhaustive Scan Certificates, 1D Ray Ceilings & Open Hunt

### 1. Signed `v5.2.1` Scan Certificates (`records/scan_certs/` & Root) + Legacy `v1.3` Ceilings

All **18** newly signed `v5.2.1-OMNI-HARDENED` scan certificates (**17** archived in [`records/scan_certs/`](records/scan_certs/) plus the re-certified $`V_4`$ ceiling [`v4_cert_10000.json`](v4_cert_10000.json) in the repository root) and the 1D ray certificate are accompanied by **3** immutable legacy `v1.3` exhaustive ceiling files in the root (**21/21** scan certificates + **3/3** 1D ray certificates automatically SHA-256 verified by CI):

| Certificate / Sector | Mode | Range | Exhaustive? | Live Cands | Survivors | Hits | SHA-256 Prefix |
| :--- | :---: | :---: | :---: | ---: | ---: | ---: | :--- |
| [`v4_cert_10000.json`](v4_cert_10000.json) *(root, v5.2.1)* | `v4` | `20–10000` | Yes | 9,719,964 | 5,172 | 0 | `7d74390ec4ad6047` |
| [`minus_cert_4097_6500.json`](minus_cert_4097_6500.json) *(root, v1.3)* | `-1` | `4097–6500` | Yes | 2,121,129 | 40,360 | 0 | `6ad2c4f9c1e9073b` |
| [`w3_M01_minus_2113_4096_scan_cert.json`](records/scan_certs/w3_M01_minus_2113_4096_scan_cert.json) | `-1` | `2113–4096` | Yes | 1,025,067 | 22,794 | 2 | `57a19e595e989c16` |
| [`plus_cert_4097_6000.json`](plus_cert_4097_6000.json) *(root, v1.3)* | `+1` | `4097–6000` | Yes | 1,201,424 | 16,407 | 0 | `a4b8b987bf7de9b9` |
| [`w3_P01_plus_3000_4096_scan_cert.json`](records/scan_certs/w3_P01_plus_3000_4096_scan_cert.json) | `+1` | `3000–4096` | Yes | 486,076 | 7,890 | 0 | `f2d8c0087b7b0ed6` |
| [`plus_cert_2106_2999.json`](plus_cert_2106_2999.json) *(root, v1.3)* | `+1` | `2106–2999` | Yes | 285,473 | 4,490 | 1 | `5471a3d78f3e619c` |
| [`w1_g2k_full_4_150_scan_cert.json`](records/scan_certs/w1_g2k_full_4_150_scan_cert.json) | `g2k` (full) | `4–150` | Yes | 344,591 | 2,746 | 631 | `21ef489255244d55` |
| [`goldbach-2k_3322_3350_scan_cert.json`](records/scan_certs/goldbach-2k_3322_3350_scan_cert.json) | `goldbach-2k` | `3322–3350` | Hit | 1,242,947 | 9,088 | 1 | `e8cb3d36957e70ec` |
| [`w4_g2k_2000d_6645_6665_scan_cert.json`](records/scan_certs/w4_g2k_2000d_6645_6665_scan_cert.json) | `goldbach-2k` | `6645–6665` | Hit | 1,233,210 | 352 | 1 | `bbadeb5adb476864` |
| [`w2_antisense_p_1000d_scan_cert.json`](records/scan_certs/w2_antisense_p_1000d_scan_cert.json) | `antisense+` | `3322–5500` | Hit | 339,712 | 3,308 | 1 | `a3d0dfe45a9bc8fb` |
| [`w2_antisense_m_1000d_scan_cert.json`](records/scan_certs/w2_antisense_m_1000d_scan_cert.json) | `antisense-` | `3322–5500` | Yes | 1,600,294 | 16,617 | 0 | `aaae9981748866da` |
| [`w2_goldbach_1000d_scan_cert.json`](records/scan_certs/w2_goldbach_1000d_scan_cert.json) | `goldbach` | `3322–5000` | Yes | 3,200,840 | 29,306 | 0 | `c733e7e41ca6c448` |
| [`w2_twin_minus_1000d_scan_cert.json`](records/scan_certs/w2_twin_minus_1000d_scan_cert.json) | `twin-` | `3322–5500` | Hit | 1,562,880 | 15,130 | 1 | `9c2b60cbd89b5689` |
| [`w2_twin_plus_1000d_scan_cert.json`](records/scan_certs/w2_twin_plus_1000d_scan_cert.json) | `twin+` | `3322–5500` | Yes | 1,333,126 | 7,086 | 0 | `a97fcf0ac306e1ae` |
| [`w2_cc1_sg_1000d_scan_cert.json`](records/scan_certs/w2_cc1_sg_1000d_scan_cert.json) | `cc1` ($`L=2`$) | `3322–5500` | Hit | 990,027 | 10,663 | 1 | `1ee60023ce56013a` |
| [`w2_cc2_sg_1000d_scan_cert.json`](records/scan_certs/w2_cc2_sg_1000d_scan_cert.json) | `cc2` ($`L=2`$) | `3322–5500` | Hit | 660,863 | 4,477 | 1 | `50f07909b5f1d10b` |
| [`w3_twin_v4_4_5000_scan_cert.json`](records/scan_certs/w3_twin_v4_4_5000_scan_cert.json) | `twin-v4` | `4–5000` | Yes | 1,730,976 | 322 | 0 | `a7068dbf48d39c0d` |
| [`w3_bitwin_L2_4_5000_scan_cert.json`](records/scan_certs/w3_bitwin_L2_4_5000_scan_cert.json) | `bitwin` ($`L=2`$) | `4–5000` | Yes | 2,077,504 | 579 | 0 | `8a5dd9a43eaba36b` |
| [`w3_sg_mirror_4_4000_scan_cert.json`](records/scan_certs/w3_sg_mirror_4_4000_scan_cert.json) | `sg-mirror` | `4–4000` | Yes | 997,002 | 2,874 | 0 | `bcf65f27668896f4` |
| [`w3_cc1_L3_4_3000_scan_cert.json`](records/scan_certs/w3_cc1_L3_4_3000_scan_cert.json) | `cc1` ($`L=3`$) | `4–3000` | Yes | 745,008 | 1,416 | 0 | `b72e30524e520cb2` |
| [`w3_cc2_L3_4_3000_scan_cert.json`](records/scan_certs/w3_cc2_L3_4_3000_scan_cert.json) | `cc2` ($`L=3`$) | `4–3000` | Yes | 497,753 | 168 | 0 | `17c1eaa50cb11aa2` |

### 2. Exhaustive 1D Near-Palindrome Ray Certification (`> 9,032 Digits`)

Archived in [`records/scan_certs/w3_near_palindrome_rays_15000.json`](records/scan_certs/w3_near_palindrome_rays_15000.json) ($`a = 2b + \delta`$, $`b \in [1, 15{,}000]`$, $`S = 2 \times 10^6`$):

| Ray | Max Bits | Survivors | Hits | All Proven $`(a, b)`$ Pairs | HL Tail ($`b \gt 15\mathrm{k}`$) | SHA-256 Prefix |
| :--- | ---: | ---: | ---: | :--- | ---: | :--- |
| `+1`, $`\delta = 1`$ | 30,002 | 259 | 4 | `(3,1), (5,2), (11,5), (19,9)` | $`2.24 \times 10^{-4}`$ | `a7fd84e5c51e8de4...` |
| `-1`, $`\delta = 1`$ | 30,002 | 441 | 3 | `(3,1), (17,8), (19,9)` | $`6.92 \times 10^{-4}`$ | `7b3134daa24f7fcb...` |
| `-1`, $`\delta = 2`$ | 30,003 | 290 | 2 | `(4,1), (8,3)` | $`4.18 \times 10^{-4}`$ | `66e3d736d00ab791...` |
| `+1`, $`\delta = 2`$ | $`\infty`$ | 0 | 0 | *Algebraically dead for all $`b \ge 1`$* | `0` | *Theorem 4.1* |

### 3. Open Frontier Sectors & How to Contribute

See [`SECTOR_REGISTRY.md`](SECTOR_REGISTRY.md) for the live board (`M-03`, `M-04`, `M-05`, `P-03`, `G2K-3K`, `GB-02`, `TP-02`, `AM-02`, `V4-02`, `RAY-02`):
1. Claim an open sector and run `bilateral_mirror_hunter_v5_2_1_omni.py` (or `near_palindrome_ray_hunter.py`) with `--resume --scan-cert`.
2. Independently verify any hit via `verify_omni_standalone.py`.
3. Add your `*_hits.json` and `*_scan_cert.json` under `records/scan_certs/` and update `SECTOR_REGISTRY.md`.
4. Open a Pull Request — every certificate and SHA-256 receipt is verified deterministically with zero central trust server.

---

## Platonic Mirror-Bicone Addendum (`v2.3` — [`platonic_mirror_addendum/`](platonic_mirror_addendum/))

> **Full Supplement Paper (12 pp., January 2027):** [`platonic_mirror_bicone_addendum_v2_3.pdf`](platonic_mirror_addendum/platonic_mirror_bicone_addendum_v2_3.pdf) · **LaTeX:** [`platonic_mirror_bicone_addendum_v2_3.tex`](platonic_mirror_addendum/platonic_mirror_bicone_addendum_v2_3.tex) · **Standalone Engine:** [`platonic_mirror_omni_v2_3.py`](platonic_mirror_addendum/platonic_mirror_omni_v2_3.py) (`32/32` Zero-RNG self-tests (+ `12/12` Cubocta-24 Hunter)) · **Live 3D Studio:** [GitHub Pages](https://dr-logvinovich.github.io/klein-v4-mirror-primes/platonic_mirror_bicone_prime_studio_v2_3_2.html) · **Folder Guide:** [`platonic_mirror_addendum/README.md`](platonic_mirror_addendum/README.md)

The self-contained subdirectory [`platonic_mirror_addendum/`](platonic_mirror_addendum/) extends Release `v2.0-OMNI` with **14 additional unconditional Level-A theorems** connecting binary mirror duality to Platonic symmetry groups, Möbius dynamics over $`\mathbb{F}_p`$, complete Brillhart–Lehmer–Selfridge $`(n+1)`$ Lucas proofs, and the constructible field $`K = \mathbb{Q}(\sqrt{2}, \sqrt{3}, \sqrt{5})`$:

| Result / Theorem | Core Algebraic Law & Verified Scope | Provenance |
| :--- | :--- | :--- |
| **Mod-3 Bicone Wave & Counter-Rotation** *(Thm. 1)* | $`B^{-a}R(N) \equiv N(B^{-1}) \pmod p`$ + exact closed trinomial formula for $`d_3(a, w)`$ (even & odd $`a`$), proving $`(3/4)^{a/2}`$ equatorial damping | Level A (`v2.3`) |
| **Platonic $`S_k`$ Extinction & Closed $`S(k)`$** *(Thm. 2)* | All 5 Platonic solids ($`V \in \{4,6,8,12,20\}`$) are 100% killed by $`F_m(B) = B^{2^m} + 1`$ in every base $`B \ge 2`$; exact modular cyclic survivor count $`S_M(k) = \sum_{1\le u\le k-1,\,k-2u\not\equiv\pm 1\pmod M}\binom{k-1}{u}`$ ($`M = F_m(B) \ge 3`$, odd $`k`$): equals $`S_\infty(k) = 2^{k-1}-1-\binom{k}{(k-1)/2}`$ for $`M \ge k`$, collapses to the Lichtenberg law $`S_3(k) = L(k-2)-[3\mid k]`$ ($`S_3(7)=21`$) at $`M=F_0(2)=3`$, and proves uniqueness of the Tetrahedron ($`k=3`$) for all $`(B,m)\ne(3,0)`$ | Level A (`v2.3`) |
| **Platonic Immunity Ceilings & $`\Phi_{|G|}(2)`$** *(Thm. 3)* | Exact ceilings $`p_{\min} \le 61`$ (Fermat, $`M=60`$), $`p_{\min} \le 13`$ (Mersenne, $`M=12`$), Mirror Chiral Wall $`p_{\min} \le 5`$ ($`M=4`$); prime $`\Phi_{120}(2) = 4{,}562{,}284{,}561 \equiv 1 \pmod{240}`$; compact Proth generator $`P_{23}(c) = (2^c+1)2^{c+23}+1`$ (100% immune to all 16 primes $`\lt 59`$, **1,273-digit** proven prime at $`c = 2102`$) | Level A (`v2.3`) |
| **Möbius Two-Bowl Dominance** *(Thm. 4)* | Elliptic $`\sigma(u) = -1/(u+1)`$ (ord 3) vs. hyperbolic $`\tau(u) = 1/(2u-1)`$ (mult $`-2`$) satisfy $`\tau(u) = \sigma(-2u)`$ ($`\mathrm{eig}(\sigma\circ\tau) = -1 \pm \sqrt{3}`$): proves $`A_p^+ \equiv A_p^-`$ for every even-order prime $`p \gt 3`$ ($`L_p^- - L_p^+ \in \{0,2\}`$) and $`A_p^+ - A_p^- \equiv +1`$ for odd-order index-2 primes $`p \equiv 7 \pmod 8`$ ($`L_p^- - L_p^+ \in \{1,3\}`$), proving Mersenne dominance at **>90% of primes** + manual CRT proofs $`L^+(12) = 6\cdot 7 - 12 = 30`$, $`L^-(12) = 9\cdot 8 - 12 = 60`$ | Level A (`v2.3`) |
| **Platonic Field $`K`$ & Mirror Frobenius Product Law** *(Thms. 6 & 11)* | $`\sqrt{3}`$-branch conductors $`\{12, 24, 60, 120\} = \{|A_4|, |S_4|, |A_5|, |I_h|\}`$, Klein kernel $`\{1, 49, 71, 119\} \cong V_4`$; $`\mathrm{Frob}_K(N)\cdot\mathrm{Frob}_K(R)`$ depends **solely on $`a \bmod 4`$**, proving double completely-split mirror pairs exist **only** on $`a \equiv 2 \pmod 4`$ (realized by 118d pair `(390, 151)`, $`N_- \equiv R_- \equiv 119 \pmod{120}`$) | Level A (`v2.3`) |
| **Galois-Cube Bijection, Layer-2 Obstruction & Shifted Quartets** *(Thm. 12)* | Exact **4/4 bijection** of Layer-1 $`V_4`$ onto $`\mathcal{F}_2 = \{+1\}\times\{\pm 1\}^2`$ on $`a \equiv 3 \pmod 4`$ (realized by `(19,9)`) vs. strict **$`\le 3/4`$ obstruction** for all 64 mod-4 classes of Layer-2 ($`w=4`$, $`g_1,g_3 \ge 3`$); MacBook Pro C99 scans ($`a \le 5000`$) certify the unique **15d** $`\Delta=2`$ quartet `(47, 17)` (`3/4` vertices) and `0` hits for $`\Delta=3`$ | [`shifted_v4_d2_5000.json`](platonic_mirror_addendum/shifted_v4_d2_5000.json) |
| **Cuboctahedral $`M=12\to 24`$ Lift & Complete `18/18` Orbits** *(Thm. 13)* | Exact Fermat immunity to $`F_2=17`$, uniform $`3/4`$ Mersenne slice ($`48\to 36 = 12\oplus 24`$), $`0/48`$ killed by $`241`$, yielding **`6 + 12 = 18`** orbits — **all 18/18 100% deterministically proven** (incl. Aurifeuillean Pocklington + Morrison/BLS $`n+1`$ for 99d `(15,17,22)` & 85d `(15,5,10)`) | [`cubocta_orbit24_18of18_proven.json`](platonic_mirror_addendum/cubocta_orbit24_18of18_proven.json) |
| **27-Point Kronecker Crystal, $`\pm 60k`$ 8-Prime Cubes & Lichtenberg Bridge** *(Thm. 14)* | 27-point crystal $`(1+2)^3 = 1+6+12+8`$ over $`\mathbb{Z}/120\mathbb{Z}`$; 18 exact 8-prime 3D Galois cubes via $`\pm 60k`$ on `(19,9)` ($`\sum\mathrm{Frob}_K=(0,0,0)`$); odd-floor double-split obstruction + first pure-binary 8/8 equatorial cube at $`a=19`$ + exact Perez/Lichtenberg (`A000975`) $`V_4`$-XOR identity $`N_+\oplus N_- = 3L(a-1)`$ | [`icosa_cubes_k2000.json`](platonic_mirror_addendum/icosa_cubes_k2000.json) |
| **3D-Pyramid Complete BLS $`(n+1)`$ Lucas Braids** *(Thm. 8)* | Upgrades 32d `(24,36,44)`, 33d `(28,40,40)`, and 39d `(10,86,32)` Mersenne $`\mathbb{Z}_3^-`$ prime braids to **100% deterministic BLS $`(n+1)`$ Lucas proofs** (zero PRP); Layer-2 $`V_4`$-$`w_4`$ census extended to $`a \le 64`$ (still 7 quartets, all $`a \le 25`$) | Level A (`v2.3`) |
| **New MacBook Pro Deterministic Mirror Records** | **482-digit** Mode `-1` (`a=1597, b=725, c=872`, `w=(5,3)`) and **413-digit** Mode `-1` (`a=1369, b=644, c=725`, `w=(1,4)`), plus independent rediscovery of 656d (`-1`), 634d (`+1`), 372d (`+1`), and $`P_{23}(1..3500)`$ (34 Proth primes up to **1,273d**, 2 mirrors) | [`hunt_deep_mac.json`](platonic_mirror_addendum/hunt_deep_mac.json) |

```bash
# Independently verify all 14 Addendum v2.3 theorems & 32/32 Zero-RNG self-tests
cd platonic_mirror_addendum
python3 platonic_mirror_omni_v2_3.py --self-test
python3 platonic_mirror_omni_v2_3.py --verify-cert proof_certificate_platonic_mirror_omni_v2_3.json
```

**Master 14-Theorem Certificate SHA-256:** `5324a814b3c64d725771a43e725bfb589d319f51b94a255270515ef973f3d733`

---

## Epistemic Standards & Anti-Overclaim Firewall

* **Level A (Proven Algebraically / Deterministically Certified):** All 11 theorems and propositions in the monograph, all 18 primality certificates, and all signed SHA-256 scan/ray receipts.
* **Level B (Finite-Modulus Census / Heuristic Score):** Finite torus survival tables up to $`M = 2520`$, truncated local singular-series resonant rankings (`--list-resonant`), and Hardy–Littlewood density constants (including whether Mode `-1` has 0% dead floors globally).
* **Level O (Open Problems / Explicitly Refuted Hypotheses):** Infinitude of mirror pairs, twins, or Cunningham chains; finiteness of $`V_4`$ quartets beyond $`(19, 9)`$; and the classical Goldbach conjecture for arbitrary even $`2n`$ (indeed, Theorem 5.2 proves that weight-3 carry-free Goldbach on $`2^k`$ **fails unconditionally** on all $`k = 2^m \ge 8`$ and on 25 values of $`k \in [4, 150]`$).

---

## Repository Structure

```text
klein-v4-mirror-primes/
├── platonic_mirror_bicone_prime_studio_v2_3_2.html # Interactive 3D Zero-RNG Studio (GitHub Pages, 20/20 self-test)
├── bilateral_mirror_hunter_v5_2_1_omni.py       # 14-mode Zero-RNG C99/GMP engine (v5.2.1-OMNI-HARDENED)
├── near_palindrome_ray_hunter.py                # 1D Quadratic-BSGS near-palindrome ray engine (v1.3)
├── verify_omni_standalone.py                    # Zero-dependency pure-Python 3 verifier (10/10 self-tests)
├── Klein_V4_Omni_World_Hunt.ipynb               # 1-click Google Colab 14-mode distributed hunt notebook
├── Logvinovich_Perez_Klein_V4_OMNI_v2_0.pdf     # Full 15-page monograph (Release v2.0-OMNI)
├── Logvinovich_Perez_Klein_V4_OMNI_v2_0.tex     # Complete reproducible LaTeX source
├── SECTOR_REGISTRY.md                           # Live global distributed hunt sector board
├── platonic_mirror_addendum/                    # Release v2.3 Platonic Mirror-Bicone Supplement (14 theorems, 32/32 + 12/12 tests)
│   ├── README.md                                # Detailed addendum guide, 14-theorem index & SHA-256 ledger
│   ├── scren_prime.png                          # Screenshot of Platonic Mirror-Bicone & Kronecker Crystal 3D Studio v2.3.2
│   ├── platonic_mirror_omni_v2_3.py             # Standalone 1-command Zero-RNG C99/Python engine (v2.3.1)
│   ├── proof_certificate_platonic_mirror_omni_v2_3.json  # Master 14-theorem JSON certificate (SHA-256 verified)
│   ├── platonic_mirror_bicone_addendum_v2_3.pdf # 12-page supplement monograph (Logvinovich & Perez, Jan 2027)
│   ├── platonic_mirror_bicone_addendum_v2_3.tex # Complete reproducible pdfLaTeX source
│   ├── cert_v2_mac.json                         # MacBook Pro v2.0 10-theorem verification certificate
│   ├── hunt_deep_mac.json                       # MacBook Pro deep hunt (482d -1, 372d +1, P_23 c<=3500, V4-w4 a<=64)
│   ├── record_minus_high.json                   # MacBook Pro 656d (-1) high-range rediscovery receipt
│   ├── record_plus_high.json                    # MacBook Pro 634d (+1) high-range rediscovery receipt
│   ├── fresh_mirror_minus_record.json           # New 413d (-1) bilateral mirror pair receipt (a=1369, b=644)
│   ├── hunt_cubocta_orbit24.py                  # Standalone C99/MP Cubocta-24 (18 orbits) & 3D Cube Hunter (12/12 tests)
│   ├── cubocta_orbit24_18of18_proven.json       # Complete 18/18 (6+12) deterministically proven orbit census (0 PRP)
│   ├── icosa_cubes_k2000.json                   # 18 exact 8-prime 3D Galois cubes via +-60k reflection (|k|<=2000)
│   ├── eq_cube_a21.json                         # Pure-binary a=21 8/8 equatorial anti-palindrome cube (21 prime pairs)
│   ├── shifted_v4_d2_5000.json                  # MacBook Pro exhaustive Delta=2 shifted-v4 scan (a<=5000: unique 15d (47,17))
│   ├── shifted_v4_d3_5000.json                  # MacBook Pro exhaustive Delta=3 shifted-v4 scan (a<=5000: 0 hits)
│   └── platonic_mirror_hunt_results_v2.json     # Standard one-command live hunt archive
├── records/
│   ├── verified_registry_v2_0.json              # 18-entry 100% proven JSON provenance ledger
│   └── scan_certs/                              # 17 signed v5.2.1 scan certs, 1D ray cert, 41/41 logs & census
├── v4_cert_10000.json                           # Re-certified v5.2.1 exhaustive Klein V4 ceiling (a <= 10,000)
├── minus_cert_4097_6500.json                    # Legacy v1.3 exhaustive Mode -1 ceiling (a <= 6500)
├── plus_cert_4097_6000.json                     # Legacy v1.3 exhaustive Mode +1 ceiling (a <= 6000)
├── plus_cert_2106_2999.json                     # Legacy v1.3 Mode +1 discovery block (2647, 910)
├── .github/workflows/verify_pr.yml              # Automated Zero-RNG CI verification workflow (85/85 + SHA-256)
├── README.md                                    # Project documentation & frontier hunt guide
└── LICENSE                                      # MIT License
```

*(Legacy `v1.3` / `v4.1-APEX-LIVE` codebase and 17-page v1.3 monograph remain archived at [Release `v1.0.0`](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/releases/tag/v1.0.0).)*

---

## Citation

If you use the theorems, certificates, or Zero-RNG C99/GMP verification suite in your research, please cite:

```bibtex
@misc{logvinovich_perez_2026_klein_v4_omni,
  author       = {Logvinovich, Victor and Perez, Jean-Claude},
  title        = {Bilateral Klein $V_4$ Sparse Binary Prime Architectures: Cubic-Band Primality Certificates, Six Covering-System Dead-Floor Theorems, 2-Adic Shielding Obstructions, and Carry-Free Goldbach Decompositions up to 2,007 Decimal Digits},
  year         = {2026},
  month        = {dec},
  version      = {v2.0-OMNI},
  publisher    = {GitHub / Zenodo},
  url          = {https://github.com/Dr-Logvinovich/klein-v4-mirror-primes}
}

@misc{logvinovich_perez_2027_platonic_mirror_v23,
  author       = {Logvinovich, Victor and Perez, Jean-Claude},
  title        = {Platonic Mirror-Bicone Prime Architectures (Addendum v2.3): M\"obius Two-Bowl Dominance, Closed-Form Cyclic Extinction, Cyclotomic Immunity Ceilings, Complete Lucas Braids, and Mirror Frobenius Product Laws in $\mathbb{Q}(\sqrt{2},\sqrt{3},\sqrt{5})$},
  year         = {2027},
  month        = {jan},
  version      = {v2.3-PLATONIC-ADDENDUM},
  publisher    = {GitHub / Zenodo},
  url          = {https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/tree/main/platonic_mirror_addendum}
}
```

## License

Released under the [MIT License](LICENSE) — Open Science, Zero-RNG, 100% Deterministic Verification.
