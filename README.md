# Bilateral Klein $`V_4`$ Binary Mirror Primes
[![Zero-RNG Deterministic Verification](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/actions/workflows/verify_pr.yml/badge.svg)](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes/actions/workflows/verify_pr.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v1.3-183e6c.svg)](Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.pdf)
[![Engine](https://img.shields.io/badge/Engine-v4.1--APEX--LIVE-0f766e.svg)](bilateral_mirror_hunter_v4_1_apex.py)
[![Zero-RNG](https://img.shields.io/badge/Audit-AST%20Zero--RNG%2010%2F10%20PASS-2e7d32.svg)](bilateral_mirror_hunter_v4_1_apex.py)
[![OEIS A080790](https://img.shields.io/badge/OEIS-A080790-b45309.svg)](https://oeis.org/A080790)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Dr-Logvinovich/klein-v4-mirror-primes/blob/main/Klein_V4_World_Hunt.ipynb)

### Deterministic 4-Integer Certificates, Covering-System Dead-Floor Theorems, and Exhaustive Verification of the $`(19, 9)`$ Quartet to $`2^{10001}`$

**Authors:**
* **Victor Logvinovich** ([ORCID 0009-0007-2040-6955](https://orcid.org/0009-0007-2040-6955) · [GitHub](https://github.com/Dr-Logvinovich/)) — Master of Physical and Mathematical Sciences, Researcher in Pedagogical Sciences (Mathematics), Kobrin, Belarus.
* **Jean-Claude Perez** ([ORCID 0000-0001-6446-2042](https://orcid.org/0000-0001-6446-2042)) — PhD in Mathematics and Computer Science, Retired IBM European AI Research Centre, Montpellier; Luc Montagnier Foundation, France.

> **Full Monograph (17 pp., Release `v1.3`):** [`Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.pdf`](Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.pdf) · **LaTeX Source:** [`Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.tex`](Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.tex)  
> **Open Distributed Hunt Board:** [`SECTOR_REGISTRY.md`](SECTOR_REGISTRY.md) · **OEIS:** Base-2 emirps ([`A080790`](https://oeis.org/A080790))

---

## Why This Matters

A **binary mirror prime** (base-2 emirp) is a prime $`N`$ whose binary reversal $`R = \mathrm{rev}_2(N) \ne N`$ is also prime. For generic large primes, reversing the bits destroys any known algebraic factorization of $`N \pm 1`$, forcing probabilistic primality tests (Miller–Rabin / Baillie–PSW) or heavy ECPP proofs.

We resolve this bottleneck by acting with the **Klein four-group** $`V_4 = \langle \mathrm{rev}_{a+1}, \mathrm{comp}_{a+1} \rangle`$ on each $`(a+1)`$-bit odd dyadic floor $`\mathcal{O}_{a+1} \subset (2^a, 2^{a+1})`$ with $`1 \le b \lt a/2`$ and $`c = a - b`$:

```text
          N+ (Hamming weight 3)             rev_(a+1)             R+ (Proth +1)
      2^a + 2^b + 1  [= 1 mod 4]       <----------------->    (2^b + 1) * 2^(a-b) + 1
                 ^                                                       ^
                 | comp_(a+1): n -> 3*2^a - n                            | comp_(a+1): gcd = 1
                 | (N+ + N- = R+ + R- = 3*2^a)                           | (whenever 3 ∤ N+)
                 v                                                       v
          N- (single 0-bit)                 rev_(a+1)             R- (Riesel -1)
    2^(a+1) - 2^b - 1  [= 3 mod 4]     <----------------->   (2^(b+1) - 1) * 2^(a-b) - 1
```

Inside two explicit linear bands — $`2b + 1 \le a \le 3b`$ (**Mode `+1`**) and $`2b + 1 \le a \le 3b - 2`$ with $`b \ge 3`$ (**Mode `-1`**) — the known factor $`2^b`$ in $`N_+ - 1`$ or $`N_- + 1`$ exceeds $`N^{1/3}`$ while the mirror $`R_\pm`$ satisfies the Proth/Riesel threshold $`k \lt 2^{a-b}`$. Consequently, **both primes in every pair** admit a **100% deterministic proof** compressed into **4 integers** $`(a, b, w_N, w_R)`$ or $`(a, b, P_N, P_R)`$, independently verifiable in **under 1 second** with zero external libraries.

### Proven Milestones (Level A — Zero Free Parameters)

| Component | Scope / Bound | Verified Result |
| :--- | :--- | :--- |
| **Exact Theorems** | 5 Theorems + 2 Props. | Klein $`V_4`$ coprimality, palindrome impossibility, Bilateral Proth–Pocklington, Bilateral Riesel–Morrison ($`Q = -1`$), 25% `+1` & 61.11% $`V_4`$ dead-floor coverings, Hardy–Littlewood density law |
| **Mode `-1` Flagship** | `(3707, 1338, 8, 3)` | **3,708 bits / 1,117 digits** — exhaustively proven largest bilateral `-1` pair up to $`a = 6500`$ ($`2^{6501}`$, 1,957 digits) |
| **Mode `+1` Flagship** | `(2647, 910, 5, 3)` | **2,648 bits / 797 digits** — exhaustively proven largest bilateral `+1` pair up to $`a = 6000`$ ($`2^{6001}`$, 1,807 digits) |
| $`\mathbf{V_4}`$ **Quartet Uniqueness** | $`a \in [20, 10000]`$ | **24,994,919 pairs** verified (0 hits) — proves $`(19, 9)`$ is the unique nontrivial Klein $`V_4`$ prime quartet up to $`2^{10001} \approx 10^{3010.6}`$ (Cramér tail $`\lt 6.58 \times 10^{-7}`$) |
| **Zero-RNG Engine** | `v4.1-APEX-LIVE` | Auto-compiled C99 APEX unified sieve (`< 5 MB` RAM/worker), GMP Base-2 Euler pre-filter, automatic AST Zero-RNG firewall, 10/10 self-tests |

---

## Flagship Discoveries (100% Bilaterally Proven)

### Mode `-1` Flagship — 3,708 bits / 1,117 exact decimal digits
* **Certificate:** `(mode = -1, a = 3707, b = 1338, P_N = 8, P_R = 3)` · **Band check:** $`2677 \le 3707 \le 4012`$
* **Formulas:**
  * $`N_- = 2^{3708} - 2^{1338} - 1 =`$ `165662389785358248000531...935191972100537489293311`
  * $`R_- = (2^{1339} - 1) \cdot 2^{2369} - 1 =`$ `165662389785358248000531...302490387900530419564543`
* **Proof law:** Riesel LLR ($`Q = 1`$) + Bilateral Morrison ($`Q = -1`$) · **SHA-256:** `9bb13f97ecdb345e62cec7d057541286de01cdf1203b0b69baf01e542def99b3`

### Mode `+1` Flagship — 2,648 bits / 797 exact decimal digits
* **Certificate:** `(mode = +1, a = 2647, b = 910, w_N = 5, w_R = 3)` · **Band check:** $`1821 \le 2647 \le 2730`$
* **Formulas:**
  * $`N_+ = 2^{2647} + 2^{910} + 1 =`$ `670499599162632988765528...024942331863720999780353`
  * $`R_+ = (2^{910} + 1) \cdot 2^{1737} + 1 =`$ `670499599162632988765528...651775871211998596300801`
* **Proof law:** Proth + Bilateral Pocklington · **SHA-256:** `ea79ae12c5c50374a29533d5564065bdd321131f40078b2990cb2de5f64daa56`

---

## Quick Start & 1-Second Independent Verification

### 1. Clone the repository

```bash
git clone https://github.com/Dr-Logvinovich/klein-v4-mirror-primes.git
cd klein-v4-mirror-primes
```

### 2. Independently verify both flagship records (Zero dependencies — Pure Python 3)

```bash
# Mode -1 Flagship (1,117 decimal digits, < 1 second)
python3 verify_certificate_standalone.py -1 3707 1338 8 3

# Mode +1 Flagship (797 decimal digits, ~0.12 seconds)
python3 verify_certificate_standalone.py +1 2647 910 5 3
```

Expected output:

```text
[PROVEN 100% DETERMINISTICALLY in 0.81s]
  Authors:     Victor Logvinovich & Jean-Claude Perez (https://github.com/Dr-Logvinovich/)
  Mode & Law:  -1 | Riesel LLR (Q=1) + Bilateral Morrison (Q=-1)
  Certificate: (a=3707, b=1338, w_N=8, w_R=3)
  Size:        3708 bits | 1117 exact decimal digits
  SHA-256:     9bb13f97ecdb345e62cec7d057541286de01cdf1203b0b69baf01e542def99b3
```

### 3. Install `gmpy2` (30x–100x GMP speedup) & run the 10/10 Zero-RNG Self-Test Suite

```bash
pip install gmpy2
python3 bilateral_mirror_hunter_v4_1_apex.py --self-test
```

`--self-test` verifies zero RNG imports/attributes/calls via Python AST inspection, auto-compiles the embedded C99 APEX sieve (`gcc`/`clang -O3 -march=native`), confirms bit-exact C99 == Python equivalence across `+1`, `-1`, and `v4`, and deterministically proves all **11/11** bilateral registry records.

---

## Record Hunt Commands (Beat the 1,117-Digit World Record!)

Every hunt command below automatically enforces the AST Zero-RNG firewall on startup, auto-compiles the C99 sieve, shows a live progress bar + exact quadratic-weighted ETA, supports crash-safe `--resume` checkpoints, and writes a signed SHA-256 scan certificate (`--scan-cert`).

### 1. Flagship World Record Hunt — First 2,000+ Digit Bilateral Mirror Prime (Mode `-1`, Sector `M-03`)

Scans the open sector immediately above our exhaustive Mode `-1` ceiling $`a = 6500`$ (1,957–2,409 decimal digits). Mode `-1` has **0% dead floors** and **1.81× higher Hardy–Littlewood fertility** ($`C_{\mathrm{band}}(-1) \approx 4.12`$ vs. $`C_{\mathrm{band}}(+1) \approx 2.28`$):

```bash
python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode -1 --a-start 8000 --a-end 6501 \
  --sieve-limit 0 --chunk-size 64 --max-hits 1 --resume \
  --out-json M-03_hits.json --out-txt M-03_hits.txt \
  --scan-cert M-03_scan_cert.json
```

### 2. Turbo Super-Shielded Record Sniper — 3,000–3,600+ Digits (`--resonant-mod 360`)

By Proposition 5.1, whenever $`\mathrm{ord}_p(2) \mid (a + 1)`$ in Mode `-1`, the prime $`p`$ is **100% algebraically blocked** from dividing either $`N_-`$ or $`R_-`$ for every $`b`$. Running with `--resonant-mod 360` concentrates compute exclusively on super-shielded floors with up to **6.47× density boost**:

```bash
python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode -1 --a-start 12000 --a-end 6501 \
  --resonant-mod 360 --sieve-limit 0 --chunk-size 64 \
  --max-hits 1 --resume \
  --out-json resonant_record_hits.json --out-txt resonant_record_hits.txt
```

**Top Super-Shielded Mode `-1` Target Floors** (all 302 odd primes $`3 \le p \le 2000`$):

| Floor $`a`$ | $`a + 1`$ | Digits | $`\mathfrak{S}_-(a)`$ | Boost vs. Avg ($`2.97`$) | Small Primes $`\le 200`$ Completely Blocked |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `3707` *(flagship)* | $`3708 = 36 \cdot 103`$ | 1,117 | `6.43` | `2.17x` | 22 primes: `3, 5, 7, 13, 19, 31, 37, 43, ...` |
| `9359` | $`9360 = 2^4 \cdot 3^2 \cdot 5 \cdot 13`$ | 2,818 | `14.49` | `4.88x` | 28 primes: `3, 5, 7, 11, 13, 17, 19, 23, ...` |
| `10079` | $`10080 = 2^5 \cdot 3^2 \cdot 5 \cdot 7`$ | 3,035 | `13.44` | `4.53x` | 25 primes: `3, 5, 7, 11, 13, 17, 19, 23, ...` |
| `10799` | $`10800 = 2^4 \cdot 3^3 \cdot 5^2`$ | 3,252 | `16.10` | `5.42x` | 26 primes: `3, 5, 7, 11, 13, 17, 19, 23, ...` |
| **`11519`** | $`\mathbf{11520 = 2^8 \cdot 3^2 \cdot 5}`$ | **3,468** | **`19.21`** | **`6.47x`** | **29 primes:** `3, 5, 7, 11, 13, 17, 19, 23, ...` |
| `15119` | $`15120 = 2^4 \cdot 3^3 \cdot 5 \cdot 7`$ | 4,552 | `16.68` | `5.62x` | 29 primes: `3, 5, 7, 11, 13, 17, 19, 23, ...` |

**Single-Floor Sniper on the #1 Highest-Boost Floor (`a = 11519`, 3,468 digits, 6.47× boost):**

```bash
python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode -1 --a-start 11519 --a-end 11519 \
  --sieve-limit 4000000 --max-hits 0 \
  --out-json floor_11519_hits.json --out-txt floor_11519_hits.txt
```

### 3. Mode `+1` World Record Hunt — 1,800–2,559+ Digits (Sector `P-04`)

Scans immediately above our exhaustive Mode `+1` ceiling $`a = 6000`$ (skips 25% of floors algebraically via Theorem 4.1 + fused cyclotomic filter):

```bash
python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode +1 --a-start 8500 --a-end 6001 \
  --sieve-limit 0 --chunk-size 64 --max-hits 1 --resume \
  --out-json P-04_hits.json --out-txt P-04_hits.txt \
  --scan-cert P-04_scan_cert.json
```

### 4. Exhaustive Klein $`V_4`$ Quartet Frontier — Beyond $`2^{10001}`$ (Sector `V4-02`)

Extends the uniqueness proof of the 20-bit quartet $`(19, 9)`$ past 3,011 digits (eliminates 61.11% of floors in $`O(1)`$ via Theorem 4.2):

```bash
python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode v4 --a-start 15000 --a-end 10001 \
  --sieve-limit 0 --chunk-size 64 --max-hits 0 --resume \
  --out-json V4-02_hits.json --out-txt V4-02_hits.txt \
  --scan-cert V4-02_scan_cert.json
```

### 5. Unattended Server / Overnight Run (`nohup` + log-friendly output)

For remote Linux servers or multi-core desktops, switch to `--bar-style line` with `--resume` so you can monitor logs cleanly and safely resume if rebooted:

```bash
nohup python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode -1 --a-start 8000 --a-end 6501 \
  --sieve-limit 0 --chunk-size 64 --max-hits 0 --resume \
  --bar-style line --out-json M-03_hits.json --out-txt M-03_hits.txt \
  --scan-cert M-03_scan_cert.json > M-03.log 2>&1 &
tail -f M-03.log
```

### 6. One-Click Cloud Hunt (Google Colab)

Click the **Open In Colab** badge at the top of this page (or open [`Klein_V4_World_Hunt.ipynb`](Klein_V4_World_Hunt.ipynb)) to run Sector `M-03` directly in Google Colab with automatic script download, `gmpy2` install, C99 sieve compilation, and live progress bar.

---

## Complete CLI Reference (`bilateral_mirror_hunter_v4_1_apex.py`)

### Utility & Verification Commands

```bash
# Show full CLI help
python3 bilateral_mirror_hunter_v4_1_apex.py --help

# Run full AST Zero-RNG audit + 10/10 self-test suite
python3 bilateral_mirror_hunter_v4_1_apex.py --self-test

# Independently verify any 4-integer certificate (outputs JSON + SHA-256)
python3 bilateral_mirror_hunter_v4_1_apex.py --verify-cert -1 3707 1338 8 3
python3 bilateral_mirror_hunter_v4_1_apex.py --verify-cert +1 2647 910 5 3

# Rank top super-shielded Mode -1 resonant floors in any interval [A_MIN, A_MAX]
python3 bilateral_mirror_hunter_v4_1_apex.py --list-resonant 6500 16000

# Export LaTeX table + OEIS/PrimePages certificate lines from a JSON hit archive
python3 bilateral_mirror_hunter_v4_1_apex.py --export-latex M-03_hits.json
```

### All Search Flags

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--mode {+1,-1,v4}` | `-1` | `-1` (Riesel–Morrison 1-zero), `+1` (Proth–Pocklington wt=3), `v4` (Klein $`V_4`$ quartet) |
| `--a-start INT` | `11520` | Top floor exponent $`a`$ (search descends from `--a-start` down to `--a-end`) |
| `--a-end INT` | `8000` | Bottom floor exponent $`a`$ |
| `--sieve-limit INT` | `0` | Odd prime cutoff $`S`$ for C99 sieve (`0` = auto-tuned optimal limit, up to `6,000,000`) |
| `--chunk-size INT` | `64` | Floors per C99 sieve chunk |
| `--micro-batch INT` | `0` | Surviving pairs per worker batch (`0` = auto-tuned `8–64` for live 2–4s bar updates) |
| `--workers INT` | CPU count | Number of parallel GMP worker processes |
| `--max-hits INT` | `1` | Stop cleanly after finding $`N`$ hits (`0` = exhaustive scan of the full range) |
| `--full-triangle` | off | Scan full triangle $`1 \le b \lt a/2`$ (outside bilateral band, $`N_\pm`$ verified via strong PRP) |
| `--resonant-mod INT` | `1` | Mode `-1` resonant filter: scan only floors with $`(a + 1) \equiv 0 \pmod M`$ (e.g., `120`, `360`, `840`) |
| `--bar-style {cr,line}` | `cr` | `cr` (single updating bar for terminal/Colab) or `line` (append log lines for `nohup`/files) |
| `--no-c` | off | Disable `gcc`/`clang` auto-compilation and force pure-Python fallback sieve |
| `--resume` | off | Enable crash-safe chunk checkpointing (`<out-json>.state.json`) |
| `--out-json PATH` | `bilateral_mirror_records_v4.json` | JSON archive for verified hits |
| `--out-txt PATH` | `bilateral_mirror_records_v4.txt` | Human-readable TXT log of hits |
| `--scan-cert PATH` | *(empty)* | Write SHA-256 signed scan certificate JSON to `PATH` |

---

## Verified 11-Entry Bilateral Registry (Release `v1.3`)

Every pair below satisfies Theorem 3.1 (`+1`) or Theorem 3.2 (`-1`) and passes `verify_certificate_standalone.py` in `< 1 s`:

| Mode | $`a`$ | $`b`$ | $`a - b`$ | Bits | Digits | Cert $`(w_N, w_R)`$ / $`(P_N, P_R)`$ | SHA-256 Receipt (Prefix) |
| :---: | ---: | ---: | ---: | ---: | ---: | :---: | :--- |
| **`-1`** | **3707** | **1338** | **2369** | **3,708** | **1,117** | **`(8, 3)`** | `9bb13f97ecdb345e...` |
| **`+1`** | **2647** | **910** | **1737** | **2,648** | **797** | **`(5, 3)`** | `ea79ae12c5c50374...` |
| `-1` | 2176 | 761 | 1415 | 2,177 | 656 | `(12, 3)` | `950df28546b93dd7...` |
| `+1` | 2105 | 815 | 1290 | 2,106 | 634 | `(3, 5)` | `e38f076f13738fdf...` |
| `+1` | 1233 | 583 | 650 | 1,234 | 372 | `(3, 5)` | `454f658d52d6aefe...` |
| `+1` | 1123 | 514 | 609 | 1,124 | 339 | `(5, 3)` | `37cd2ddf856fb095...` |
| `-1` | 755 | 327 | 428 | 756 | 228 | `(1, 9)` | `9317070de105da7a...` |
| `-1` | 463 | 170 | 293 | 464 | 140 | `(7, 3)` | `ff163c6bc77a7eb2...` |
| `-1` | 390 | 151 | 239 | 391 | 118 | `(7, 5)` | `03dc2979c662e3c1...` |
| `-1` | 19 | 9 | 10 | 20 | 7 | `(1, 5)` | `8ddf70bf1b43a46b...` |
| `+1` | 19 | 9 | 10 | 20 | 6 | `(3, 5)` | `595e4ecf75f77147...` |

<details>
<summary><b>Click to expand full 64-character SHA-256 provenance ledger (all 11 certificates + 3 bundled scan receipts)</b></summary>

Canonical certificate hash string: `KLEIN_V4_MIRROR_V2|{mode}|{a}|{b}|{w_N}|{w_R}`

```text
-1 | (3707, 1338, 8, 3)  [1,117d] : 9bb13f97ecdb345e62cec7d057541286de01cdf1203b0b69baf01e542def99b3
+1 | (2647,  910, 5, 3)  [  797d] : ea79ae12c5c50374a29533d5564065bdd321131f40078b2990cb2de5f64daa56
-1 | (2176,  761, 12, 3) [  656d] : 950df28546b93dd7f7fc557c45566681809bfaae53fa7e267a0874ac890f3754
+1 | (2105,  815, 3, 5)  [  634d] : e38f076f13738fdfe6fe535f316d6f6f6c2f006d5fd724cce98725cf9ece4037
+1 | (1233,  583, 3, 5)  [  372d] : 454f658d52d6aefe58786266aa6262756e1b89cb55138aa583999bdcc7214be4
+1 | (1123,  514, 5, 3)  [  339d] : 37cd2ddf856fb09545c9940e3f6fb260994923287271d53dafb00cc809c0d0a1
-1 | ( 755,  327, 1, 9)  [  228d] : 9317070de105da7a1b3cccea9fc275710c4727b889b41643fb70beeea0c3c112
-1 | ( 463,  170, 7, 3)  [  140d] : ff163c6bc77a7eb200040a2eb097ca4b4f2fd8a9dd5233edf610f4d291cd57e1
-1 | ( 390,  151, 7, 5)  [  118d] : 03dc2979c662e3c1fcfac698a07d7e49e828d2da6cdaa9e7e7d5c32f19deab0c
-1 | (  19,    9, 1, 5)  [20b V4] : 8ddf70bf1b43a46bfab136378dc2f0455fcd181e8c7b9e0d396fc53febfbdb71
+1 | (  19,    9, 3, 5)  [20b V4] : 595e4ecf75f77147110fb6a1fbb4adbc7b684451e14462bc2fc919f2dfb78c51

minus_cert_4097_6500.json         : 6ad2c4f9c1e9073b0a825c19dcd7a2856ffede815851cbc90dd098252a6cdba6
plus_cert_4097_6000.json          : a4b8b987bf7de9b9bae58b678556a8c85b7f594a7b1254549d716be0c61d7f24
plus_cert_2106_2999.json          : 5471a3d78f3e619c35c7c33ff0d8ff82d4a84bcf6a931b0b9d46c67fe2582a3a
```

</details>

---

## Exhaustive Scan Certificates & Open Distributed Hunt

### Completed Exhaustive Blocks

| Certificate / Sector | Mode | Range $`a`$ | Floors (DeadFW) | Live Cands | Survivors | Hits | SHA-256 Prefix |
| :--- | :---: | :---: | ---: | ---: | ---: | :---: | :--- |
| `v4_cert_10000.json` | `v4` | `20–10000` | 9,981 (6,100) | 9,719,964 | 5,172 | 0 | `0d855c28c2667f9a` |
| [`minus_cert_4097_6500.json`](minus_cert_4097_6500.json) | `-1` | `4097–6500` | 2,404 (0) | 2,121,129 | 40,360 | 0 | `6ad2c4f9c1e9073b` |
| [`plus_cert_4097_6000.json`](plus_cert_4097_6000.json) | `+1` | `4097–6000` | 1,904 (476) | 1,201,424 | 16,407 | 0 | `a4b8b987bf7de9b9` |
| [`plus_cert_2106_2999.json`](plus_cert_2106_2999.json) | `+1` | `2106–2999` | 894 (223) | 285,473 | 4,490 | 1 | `5471a3d78f3e619c` |
| `P-01` (`v2.1` archive) | `+1` | `3000–4096` | 1,097 (—) | 648,601 | 10,581 | 0 | *logged* |
| `M-01` (`v2.1` archive) | `-1` | `2113–4096` | 1,984 (—) | 1,025,067 | 30,870 | 2 | *logged* |

### Open Sectors (see [`SECTOR_REGISTRY.md`](SECTOR_REGISTRY.md))

* **`M-03`** (`Mode -1`, $`a \in [6501, 8000]`$) — Target: first **2,000+ digit** bilaterally proven binary mirror prime!
* **`M-04`** (`Mode -1`, $`a \in [8001, 10000]`$) — 2,409–3,011 digits.
* **`M-05`** (`Mode -1`, $`a \in [10001, 12000]`$) — 3,011–3,613 digits (contains #1 super-shielded floor $`a = 11519`$, 6.47× boost).
* **`P-04`** (`Mode +1`, $`a \in [6001, 8500]`$) — Target: first **1,800+ digit** Mode `+1` bilateral record.
* **`V4-02`** (`Mode v4`, $`a \in [10001, 15000]`$) — Extend Klein $`V_4`$ quartet uniqueness beyond 3,011 digits.

### How to Contribute a Discovery or Scan Certificate (4 Steps)

1. Pick an open sector in [`SECTOR_REGISTRY.md`](SECTOR_REGISTRY.md) and run `bilateral_mirror_hunter_v4_1_apex.py` (locally or in Colab) with `--resume` and `--scan-cert`.
2. Independently verify any hit with `python3 verify_certificate_standalone.py <mode> <a> <b> <w_N> <w_R>`.
3. Add your `*_hits.json` and `*_scan_cert.json` and update `SECTOR_REGISTRY.md` / `records/`.
4. Open a Pull Request — every 4-integer certificate and SHA-256 scan receipt is verified deterministically without any central trust server.

---

## Epistemic Standards & Anti-Overclaim Firewall

* **Zero-RNG AST Firewall:** `bilateral_mirror_hunter_v4_1_apex.py` statically audits its own AST (`Import`, `ImportFrom`, `Attribute`, `Call`) on every `--self-test` and automatically at the start of every search run to guarantee bit-for-bit determinism.
* **Zero-Dependency Verification:** Every record is independently verifiable with `verify_certificate_standalone.py` using only the Python 3 standard library.
* **Strict Level-A Separation:** All theorems, propositions, certificates, and exhaustive ceilings are strictly proven and explicitly separated from open conjectures (neither infinitude of bilateral mirror pairs nor finiteness of Klein $`V_4`$ quartets beyond $`(19, 9)`$ is proved by finite covering systems; $`1.676\%`$ of $`V_4`$ cells survive modulo $`2520`$).

---

## Repository Structure

```text
klein-v4-mirror-primes/
├── bilateral_mirror_hunter_v4_1_apex.py                 # Zero-RNG C99/GMP search engine (v4.1-APEX-LIVE)
├── verify_certificate_standalone.py                     # Zero-dependency pure-Python 3 certificate verifier
├── Klein_V4_World_Hunt.ipynb                            # 1-click Google Colab distributed hunt notebook
├── Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.pdf    # Full 17-page monograph (Release v1.3)
├── Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.tex    # Complete reproducible LaTeX source
├── SECTOR_REGISTRY.md                                   # Open distributed hunt sector board
├── records/                                             # Verified certificate registry & provenance archives
├── minus_cert_4097_6500.json                            # Signed exhaustive Mode -1 ceiling receipt (a <= 6500)
├── plus_cert_4097_6000.json                             # Signed exhaustive Mode +1 ceiling receipt (a <= 6000)
├── plus_cert_2106_2999.json                             # Signed Mode +1 discovery block receipt (2647, 910)
├── README.md                                            # Project documentation & record hunt guide
└── LICENSE                                              # MIT License
```

---

## Citation

If you use the theorems, certificates, or C99/GMP verification suite in your research, please cite:

```bibtex
@misc{logvinovich_perez_2026_klein_v4_mirror_primes,
  author       = {Logvinovich, Victor and Perez, Jean-Claude},
  title        = {Bilateral Klein $V_4$ Binary Mirror Primes: Deterministic 4-Integer Certificates, Covering-System Dead-Floor Theorems, and Exhaustive Verification of the $(19, 9)$ Quartet to $2^{10001}$},
  year         = {2026},
  month        = {dec},
  version      = {v1.3},
  publisher    = {GitHub / Zenodo},
  url          = {https://github.com/Dr-Logvinovich/klein-v4-mirror-primes}
}
```

## License

Released under the [MIT License](LICENSE) — Open Science, Zero-RNG, 100% Deterministic Verification.
