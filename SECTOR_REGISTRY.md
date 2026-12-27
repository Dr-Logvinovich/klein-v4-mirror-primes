# Global Distributed Hunt — Sector Registry

**Project Leads:** Victor Logvinovich (ORCID: 0009-0007-2040-6955) & Jean-Claude Perez (ORCID: 0000-0001-6446-2042)

Every sector below can be run in Google Colab (`Klein_V4_World_Hunt.ipynb`) or on a desktop CPU with `bilateral_mirror_hunter_v4_1_apex.py`. Because every hit reduces to a **4-integer certificate `(a, b, w_N, w_R)`** independently verifiable in `< 1s`, **no central trust server is required**.

---

## Track A: Mode `-1` Bilateral Band (`2b+1 <= a <= 3b-2`, Riesel–Morrison $Q=-1$)

| Sector ID | Range $a$ | Digit Scale | Status | Discoverer / Notes |
| :---: | :---: | :---: | :--- | :--- |
| `M-01` | `4096 -> 2113` | 636–1,234 | **COMPLETE** | **V. Logvinovich & J.-C. Perez** — Hits: `(3707, 1338)` [1,117d], `(2176, 761)` [656d] |
| `M-02` | `6500 -> 4097` | 1,234–1,957 | `OPEN` | ~28 min on 2-core Colab (`λ ≈ 1.08`, 66% chance of ≥1 hit) |
| `M-03` | `8000 -> 6501` | 1,957–2,409 | `OPEN` | Target: First 2,000+ digit bilaterally proven binary emirp |
| `M-04` | `10000 -> 8001` | 2,409–3,011 | `OPEN` | Target: 2,500–3,000 digits |
| `M-05` | `12000 -> 10001` | 3,011–3,613 | `OPEN` | Includes super-shielded resonant floor `a = 11519` (`HL Boost = 18.97`) |
| `M-06` | `15000 -> 12001` | 3,613–4,516 | `OPEN` | Multi-core workstation / Colab Pro High-RAM |
| `M-07` | `16500 -> 15001` | 4,517–4,968 | **SUBMITTED** | **Alexandre Denis (@Alex8413300)** — Hit: `(16229, 7820)` [4,886d] ([scan cert](records/M-07_scan_cert.json), partial scan: stopped at first hit, `--max-hits 1`) |

---

## Track B: Mode `+1` Bilateral Band (`2b+1 <= a <= 3b`, Proth–Pocklington, 25% Dead-Floor Skip)

| Sector ID | Range $a$ | Digit Scale | Status | Discoverer / Notes |
| :---: | :---: | :---: | :--- | :--- |
| `P-01` | `4096 -> 3000` | 904–1,234 | **COMPLETE** | **V. Logvinovich & J.-C. Perez** — 0 hits (`648,601` cands verified) |
| `P-02` | `2999 -> 2106` | 634–903 | `OPEN` | **< 1 min on Colab** — completes full `+1` catalog up to `a = 4096` |
| `P-03` | `6000 -> 4097` | 1,234–1,806 | `OPEN` | **~9 min on 2-core Colab** (`λ ≈ 0.89`, first 1,200+ digit `+1` record!) |
| `P-04` | `8500 -> 6001` | 1,807–2,559 | `OPEN` | Target: 2,000+ digit Hamming-weight-3 bilateral mirror pair |
| `P-05` | `12000 -> 8501` | 2,559–3,613 | `OPEN` | Target: 3,000+ digit Hamming-weight-3 bilateral mirror pair |

---

## Track C: Klein $V_4$ Prime Quartets (`--mode v4`, 61.11% Dead-Floor Skip)

| Sector ID | Range $a$ | Digit Scale | Status | Discoverer / Notes |
| :---: | :---: | :---: | :--- | :--- |
| `V4-01` | `10000 -> 20` | 7–3,011 | **COMPLETE** | **V. Logvinovich & J.-C. Perez** — **0 hits** (`24,994,919` pairs, SHA-256 `0d855c28c2667f9a`) |
| `V4-02` | `15000 -> 10001` | 3,011–4,516 | `OPEN` | Extends uniqueness proof of `(19, 9)` to 4,516 digits |
| `V4-03` | `20000 -> 15001` | 4,516–6,021 | `OPEN` | Extends uniqueness proof of `(19, 9)` to 6,021 digits |

---

## How to Claim and Submit a Sector
1. Run your sector with `--scan-cert <sector_id>_cert.json` and `--out-json <sector_id>_hits.json`.
2. Open a Pull Request adding any new hits to `records/verified_registry.json` and updating your row in `SECTOR_REGISTRY.md`.
3. Wait for the green checkmark from **GitHub Actions CI** (`verify_pr.yml`).
