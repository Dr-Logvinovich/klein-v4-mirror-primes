# Bilateral Klein $V_4$ Binary Mirror Primes

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v1.3-183e6c.svg)](Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.pdf)
[![Engine](https://img.shields.io/badge/Engine-v4.1--APEX--LIVE-0f766e.svg)](bilateral_mirror_hunter_v4_1_apex.py)
[![Zero-RNG](https://img.shields.io/badge/Audit-AST%20Zero--RNG%2010%2F10%20PASS-2e7d32.svg)](bilateral_mirror_hunter_v4_1_apex.py)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Dr-Logvinovich/klein-v4-mirror-primes/blob/main/Klein_V4_World_Hunt.ipynb)

**Deterministic 4-Integer Certificates, Covering-System Dead-Floor Theorems, and Exhaustive Verification of the $(19, 9)$ Quartet to $2^{10001}$**

**Authors:**
* **Victor Logvinovich** ([ORCID 0009-0007-2040-6955](https://orcid.org/0009-0007-2040-6955) · [GitHub](https://github.com/Dr-Logvinovich/)) — Master of Physical and Mathematical Sciences, Researcher in Pedagogical Sciences (Mathematics), Kobrin, Belarus.
* **Jean-Claude Perez** ([ORCID 0000-0001-6446-2042](https://orcid.org/0000-0001-6446-2042)) — PhD in Mathematics and Computer Science, Retired IBM European AI Research Centre, Montpellier; Luc Montagnier Foundation, France.

> **Monograph (Release `v1.3`):** [`Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.pdf`](Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.pdf) | LaTeX source: [`Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.tex`](Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.tex)
> **OEIS Reference:** Base-2 emirps ([`A080790`](https://oeis.org/A080790))

---

## Overview

A **binary mirror prime** (base-2 emirp) is a prime $N$ whose bitwise reversal $R = \mathrm{rev}_2(N) \ne N$ is also prime. Acting with the Klein four-group $V_4 = \langle \mathrm{rev}_{a+1},\, \mathrm{comp}_{a+1} \rangle$ on each $(a+1)$-bit odd dyadic floor $\mathcal{O}_{a+1} \subset [2^a, 2^{a+1}-1]$ couples two dual sparse binary families for $1 \le b < a/2$ (with $c = a - b$):

* **Mode `+1` (Hamming weight 3):**
  $$N_+ = 2^a + 2^b + 1 \quad \longleftrightarrow \quad R_+ = (2^b + 1)2^{a-b} + 1$$
* **Mode `-1` (single 0-bit, Hamming weight $a$):**
  $$N_- = 2^{a+1} - 2^b - 1 \quad \longleftrightarrow \quad R_- = (2^{b+1} - 1)2^{a-b} - 1$$

Inside explicit bilateral bands ($2b+1 \le a \le 3b$ for Mode `+1`; $2b+1 \le a \le 3b-2,\, b \ge 3$ for Mode `-1`), **both** $N_\pm$ and $R_\pm$ admit **100% deterministic primality proofs** compressed into a compact **4-integer certificate** $(a, b, w_N, w_R)$ verifiable in under one second using only the Python 3 standard library.

### Proven Highlights (Level A, Zero Free Parameters)

| Component | Bound / Scope | Verified Result |
| :--- | :--- | :--- |
| **Exact Theorems** | 5 Theorems + 2 Props. | Klein $V_4$ coprimality ($N_+ + N_- = 3\cdot 2^a$), palindrome impossibility, Bilateral Proth–Pocklington, Bilateral Riesel–Morrison ($Q=-1$), 25% `+1` & 61.11% $V_4$ dead-floor coverings, Hardy–Littlewood density law |
| **Mode `-1` Flagship** | `(3707, 1338, 8, 3)` | **3,708 bits / 1,117 digits** — exhaustively proven largest bilateral `-1` pair up to $a = 6{,}500$ ($2^{6501}$, 1,957 digits) |
| **Mode `+1` Flagship** | `(2647, 910, 5, 3)` | **2,648 bits / 797 digits** — exhaustively proven largest bilateral `+1` pair up to $a = 6{,}000$ ($2^{6001}$, 1,807 digits) |
| **Klein $V_4$ Quartet Uniqueness** | $a \in [20, 10{,}000]$ | **24,994,919 pairs** checked (0 hits) — proves $(a=19, b=9)$ is the unique nontrivial Klein $V_4$ prime quartet up to $2^{10001} \approx 10^{3010.6}$ (Cramér tail $< 6.58 \times 10^{-7}$) |
| **Zero-RNG Engine** | `v4.1-APEX-LIVE` | Auto-compiled C99 APEX unified sieve (`< 5 MB` RAM/worker), GMP Base-2 Euler pre-filter, AST Zero-RNG firewall, 10/10 self-tests |

---

## Quick Start & 1-Second Verification

### 1. Clone the repository

```bash
git clone [https://github.com/Dr-Logvinovich/klein-v4-mirror-primes.git](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes.git)
cd klein-v4-mirror-primes
```

### 2. Independently verify both flagship records (Zero dependencies — Pure Python 3)

```bash
# Mode -1 Flagship: 3,708 bits / 1,117 decimal digits (~0.97s)
python3 verify_certificate_standalone.py -1 3707 1338 8 3

# Mode +1 Flagship: 2,648 bits / 797 decimal digits (~0.12s)
python3 verify_certificate_standalone.py +1 2647 910 5 3
```

### 3. Install `gmpy2` (recommended: 30x–100x C-GMP speedup) & run the 10/10 Self-Test Suite

```bash
pip install gmpy2
python3 bilateral_mirror_hunter_v4_1_apex.py --self-test
```

`--self-test` executes the AST Zero-RNG Firewall (blocking all `random`/`secrets`/`urandom` imports, attributes, and calls), auto-compiles the embedded C99 APEX sieve (`gcc -O3 -march=native`), verifies bit-exact equivalence between C99 and Python sieves across all modes (`+1`, `-1`, `v4`), and deterministically proves all **11/11** registry records.

---

## Record Hunt Commands (Beat the 1,117-Digit World Record!)

All search commands below automatically run the AST Zero-RNG audit on startup, compile the C99 sieve, display a live progress bar + quadratic-weighted ETA, save crash-safe checkpoints (`--resume`), and emit a cryptographic SHA-256 scan certificate (`--scan-cert`).

### 1. Flagship World Record Hunt — First 2,000+ Digit Bilateral Mirror Prime (Mode `-1`, Sector `M-03`)

Targets the open sector immediately above our exhaustive ceiling $a = 6{,}500$ ($1{,}957$–$2{,}409$ decimal digits). Mode `-1` has **0% dead floors** and **$1.81\times$ higher Hardy–Littlewood fertility** than Mode `+1`:

```bash
python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode -1 --a-start 8000 --a-end 6501 \
  --sieve-limit 0 --chunk-size 64 --max-hits 1 --resume \
  --out-json M-03_hits.json --out-txt M-03_hits.txt \
  --scan-cert M-03_scan_cert.json
```

### 2. Turbo Super-Shielded Record Sniper — 3,000–3,600+ Digits (`--resonant-mod 360`)

Uses Proposition 5.1 to scan **only super-shielded resonant floors** $(a+1) \equiv 0 \pmod{360}$, where up to 29 small primes $\le 200$ are 100% algebraically blocked (up to **$6.47\times$ local prime-pair density boost** at $a = 11{,}519$, $\mathfrak{S}_-(11519) = 19.21$):

```bash
python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode -1 --a-start 12000 --a-end 6501 \
  --resonant-mod 360 --sieve-limit 0 --chunk-size 64 \
  --max-hits 1 --resume \
  --out-json resonant_record_hits.json --out-txt resonant_record_hits.txt
```

> **Single-Floor Sniper on the Highest-Boost Floor (`a = 11519`, 3,468 digits, 6.47x boost):**
> ```bash
> python3 bilateral_mirror_hunter_v4_1_apex.py \
>   --mode -1 --a-start 11519 --a-end 11519 \
>   --sieve-limit 4000000 --max-hits 0 \
>   --out-json floor_11519_hits.json --out-txt floor_11519_hits.txt
> ```

### 3. Mode `+1` World Record Hunt — 1,800–2,559+ Digits (Sector `P-04`)

Targets the open sector immediately above our exhaustive Mode `+1` ceiling $a = 6{,}000$ (automatically skips 25% of floors via Theorem 4.1 + fused cyclotomic filter):

```bash
python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode +1 --a-start 8500 --a-end 6001 \
  --sieve-limit 0 --chunk-size 64 --max-hits 1 --resume \
  --out-json P-04_hits.json --out-txt P-04_hits.txt \
  --scan-cert P-04_scan_cert.json
```

### 4. Exhaustive Klein $V_4$ Quartet Frontier — Beyond $2^{10001}$ (Sector `V4-02`)

Extends the uniqueness proof of the 20-bit quartet $(19, 9)$ past 3,011 digits (automatically eliminates 61.11% of floors in $O(1)$ via Theorem 4.2):

```bash
python3 bilateral_mirror_hunter_v4_1_apex.py \
  --mode v4 --a-start 15000 --a-end 10001 \
  --sieve-limit 0 --chunk-size 64 --max-hits 0 --resume \
  --out-json V4-02_hits.json --out-txt V4-02_hits.txt \
  --scan-cert V4-02_scan_cert.json
```

### 5. One-Click Cloud Hunt (Google Colab)

Click the **Open In Colab** badge at the top of this page (or open [`Klein_V4_World_Hunt.ipynb`](Klein_V4_World_Hunt.ipynb)) to run Sector `M-03` directly on free or Pro Colab CPUs with zero manual setup.

---

## Complete CLI Reference (`bilateral_mirror_hunter_v4_1_apex.py`)

### Utility & Verification Commands

```bash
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
| `--mode {+1,-1,v4}` | `-1` | `-1` (Riesel–Morrison 1-zero), `+1` (Proth–Pocklington wt=3), `v4` (Klein $V_4$ quartet) |
| `--a-start INT` | `11520` | Top floor exponent $a$ (search descends from `--a-start` down to `--a-end`) |
| `--a-end INT` | `8000` | Bottom floor exponent $a$ |
| `--sieve-limit INT` | `0` | Odd prime cutoff $S$ for C99 sieve (`0` = auto-tuned optimal limit, up to `6,000,000`) |
| `--chunk-size INT` | `64` | Floors per C99 sieve chunk |
| `--micro-batch INT` | `0` | Surviving pairs per worker batch (`0` = auto-tuned `8–64` for live 2–4s bar updates) |
| `--workers INT` | CPU count | Number of parallel GMP worker processes |
| `--max-hits INT` | `1` | Stop cleanly after finding $N$ hits (`0` = exhaustive scan of the full range) |
| `--full-triangle` | off | Scan full triangle $1 \le b < a/2$ (beyond bilateral deterministic band; $N_\pm$ verified via PRP) |
| `--resonant-mod INT` | `1` | Mode `-1` resonant filter: scan only floors with $(a+1) \equiv 0 \pmod M$ (e.g., `120`, `360`, `840`) |
| `--bar-style {cr,line}` | `cr` | `cr` (single updating bar for terminal/Colab) or `line` (append log lines for `nohup`/files) |
| `--no-c` | off | Disable `gcc`/`clang` auto-compilation and force pure-Python fallback sieve |
| `--resume` | off | Enable crash-safe chunk checkpointing (`<out-json>.state.json`) |
| `--out-json PATH` | `bilateral_mirror_records_v4.json` | JSON archive for verified hits |
| `--out-txt PATH` | `bilateral_mirror_records_v4.txt` | Human-readable TXT log of hits |
| `--scan-cert PATH` | *(empty)* | Write SHA-256 signed scan certificate JSON to `PATH` |

---

## Verified 11-Entry Bilateral Registry (Release `v1.3`)

Every entry below is 100% deterministically proven by Theorem 3.1 (Mode `+1`) or Theorem 3.2 (Mode `-1`) and passes `verify_certificate_standalone.py` in `< 1 s`:

| Mode | $a$ | $b$ | $a-b$ | Bits | Digits | Cert $(w_N, w_R)$ / $(P_N, P_R)$ | SHA-256 Receipt (Prefix) |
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

---

## Exhaustive Cryptographic Scan Certificates & Open Sectors

### Completed Exhaustive Blocks

| Certificate / Sector | Mode | Range $a$ | Floors (DeadFW) | Live Cands | Survivors | Hits | SHA-256 Prefix |
| :--- | :---: | :---: | ---: | ---: | ---: | :---: | :--- |
| `v4_cert_10000.json` | `v4` | `20–10000` | 9,981 (6,100) | 9,719,964 | 5,172 | 0 | `0d855c28c2667f9a` |
| [`minus_cert_4097_6500.json`](minus_cert_4097_6500.json) | `-1` | `4097–6500` | 2,404 (0) | 2,121,129 | 40,360 | 0 | `6ad2c4f9c1e9073b` |
| [`plus_cert_4097_6000.json`](plus_cert_4097_6000.json) | `+1` | `4097–6000` | 1,904 (476) | 1,201,424 | 16,407 | 0 | `a4b8b987bf7de9b9` |
| [`plus_cert_2106_2999.json`](plus_cert_2106_2999.json) | `+1` | `2106–2999` | 894 (223) | 285,473 | 4,490 | 1 | `5471a3d78f3e619c` |
| `P-01` (`v2.1` archive) | `+1` | `3000–4096` | 1,097 (—) | 648,601 | 10,581 | 0 | *logged* |
| `M-01` (`v2.1` archive) | `-1` | `2113–4096` | 1,984 (—) | 1,025,067 | 30,870 | 2 | *logged* |

### Open Distributed Hunt Sectors (see [`SECTOR_REGISTRY.md`](SECTOR_REGISTRY.md))

* **`M-03`** (`Mode -1`, $a \in [6501, 8000]$) — First 2,000+ digit bilaterally proven binary mirror prime!
* **`M-04`** (`Mode -1`, $a \in [8001, 10000]$) — 2,409–3,011 digits.
* **`M-05`** (`Mode -1`, $a \in [10001, 12000]$) — 3,011–3,613 digits (contains super-shielded floor $a = 11{,}519$, $6.47\times$ boost).
* **`P-04`** (`Mode +1`, $a \in [6001, 8500]$) — First 1,800+ digit Mode `+1` bilateral record.
* **`V4-02`** (`Mode v4`, $a \in [10001, 15000]$) — Extend Klein $V_4$ quartet uniqueness beyond 3,011 digits.

To contribute a discovery or an exhaustive scan certificate, open a Pull Request updating `SECTOR_REGISTRY.md` / `records/` with your `*_hits.json` and `*_scan_cert.json`. Every 4-integer certificate is independently verified without any central trust server.

---

## Repository Structure

```text
klein-v4-mirror-primes/
├── bilateral_mirror_hunter_v4_1_apex.py                 # Main Zero-RNG C99/GMP search engine (v4.1-APEX-LIVE)
├── verify_certificate_standalone.py                     # Zero-dependency pure-Python 3 certificate verifier
├── Klein_V4_World_Hunt.ipynb                            # 1-click Google Colab distributed hunt notebook
├── Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.pdf    # Full 17-page monograph (Release v1.3)
├── Logvinovich_Perez_Klein_V4_Mirror_Primes_v1_3.tex    # Complete reproducible LaTeX source
├── SECTOR_REGISTRY.md                                   # Open distributed hunt sector board
├── records/                                             # Verified certificate registry & provenance archives
├── minus_cert_4097_6500.json                            # Signed exhaustive Mode -1 ceiling receipt (a <= 6500)
├── plus_cert_4097_6000.json                             # Signed exhaustive Mode +1 ceiling receipt (a <= 6000)
├── plus_cert_2106_2999.json                             # Signed Mode +1 discovery block receipt (2647, 910)
└── LICENSE                                              # MIT License
```

---

## Citation

If you use the theorems, certificates, or C99/GMP verification suite in your work, please cite:

```bibtex
@misc{logvinovich_perez_2026_klein_v4_mirror_primes,
  author       = {Logvinovich, Victor and Perez, Jean-Claude},
  title        = {Bilateral Klein $V_4$ Binary Mirror Primes: Deterministic 4-Integer Certificates, Covering-System Dead-Floor Theorems, and Exhaustive Verification of the $(19, 9)$ Quartet to $2^{10001}$},
  year         = {2026},
  month        = {dec},
  version      = {v1.3},
  publisher    = {GitHub / Zenodo},
  url          = {[https://github.com/Dr-Logvinovich/klein-v4-mirror-primes](https://github.com/Dr-Logvinovich/klein-v4-mirror-primes)}
}
```

## License

Released under the [MIT License](LICENSE) — Open Science, Zero-RNG, 100% Deterministic Verification.
