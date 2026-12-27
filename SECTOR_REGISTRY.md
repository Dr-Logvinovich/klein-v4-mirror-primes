# Global Distributed Hunt — Open Sector Registry (`v2.0-OMNI`)

Every closed sector below is backed by an immutable cryptographic SHA-256 certificate archived in `records/scan_certs/` or the repository root (automatically verified by GitHub Actions CI). Volunteers can claim any **OPEN** sector via Pull Request using [`Klein_V4_Omni_World_Hunt.ipynb`](Klein_V4_Omni_World_Hunt.ipynb) or `bilateral_mirror_hunter_v5_2_1_omni.py --resume --scan-cert ...`.

## Closed & Cryptographically Certified Sectors

| Sector ID | Mode | Range | Status | Hits | Certificate File | SHA-256 Prefix |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `V4-01` | `v4` | $a \in [20, 10000]$ | **CLOSED (`v5.2.1` SHA-256)** | 0 | [`v4_cert_10000.json`](v4_cert_10000.json) | `7d74390ec4ad6047` |
| `M-01` | `-1` | $a \in [2113, 4096]$ | **CLOSED (`v5.2.1` SHA-256)** | 2 | [`records/scan_certs/w3_M01_minus_2113_4096_scan_cert.json`](records/scan_certs/w3_M01_minus_2113_4096_scan_cert.json) | `57a19e595e989c16` |
| `M-02` | `-1` | $a \in [4097, 6500]$ | **CLOSED (Exhaustive)** | 0 | [`minus_cert_4097_6500.json`](minus_cert_4097_6500.json) | `6ad2c4f9c1e9073b` |
| `P-00` | `+1` | $a \in [2106, 2999]$ | **CLOSED (Exhaustive)** | 1 | [`plus_cert_2106_2999.json`](plus_cert_2106_2999.json) | `5471a3d78f3e619c` |
| `P-01` | `+1` | $a \in [3000, 4096]$ | **CLOSED (`v5.2.1` SHA-256)** | 0 | [`records/scan_certs/w3_P01_plus_3000_4096_scan_cert.json`](records/scan_certs/w3_P01_plus_3000_4096_scan_cert.json) | `f2d8c0087b7b0ed6` |
| `P-02` | `+1` | $a \in [4097, 6000]$ | **CLOSED (Exhaustive)** | 0 | [`plus_cert_4097_6000.json`](plus_cert_4097_6000.json) | `a4b8b987bf7de9b9` |
| `G2K-00` | `goldbach-2k` (full) | $k \in [4, 150]$ | **CLOSED (Exhaustive)** | 631 | [`records/scan_certs/w1_g2k_full_4_150_scan_cert.json`](records/scan_certs/w1_g2k_full_4_150_scan_cert.json) | `21ef489255244d55` |
| `G2K-1K` | `goldbach-2k` | $k \in [3322, 3350]$ | **HIT (1,007d)** | 1 | [`records/scan_certs/goldbach-2k_3322_3350_scan_cert.json`](records/scan_certs/goldbach-2k_3322_3350_scan_cert.json) | `e8cb3d36957e70ec` |
| `G2K-2K` | `goldbach-2k` | $k \in [6645, 6665]$ | **HIT (2,007d Flagship!)** | 1 | [`records/scan_certs/w4_g2k_2000d_6645_6665_scan_cert.json`](records/scan_certs/w4_g2k_2000d_6645_6665_scan_cert.json) | `bbadeb5adb476864` |
| `GB-01` | `goldbach` ($3\cdot 2^a$) | $a \in [3322, 5000]$ | **CLOSED (Exhaustive)** | 0 | [`records/scan_certs/w2_goldbach_1000d_scan_cert.json`](records/scan_certs/w2_goldbach_1000d_scan_cert.json) | `c733e7e41ca6c448` |
| `AM-01` | `antisense-` | $a \in [3322, 5500]$ | **CLOSED (Exhaustive)** | 0 | [`records/scan_certs/w2_antisense_m_1000d_scan_cert.json`](records/scan_certs/w2_antisense_m_1000d_scan_cert.json) | `aaae9981748866da` |
| `TP-01` | `twin+` | $a \in [3322, 5500]$ | **CLOSED (Exhaustive)** | 0 | [`records/scan_certs/w2_twin_plus_1000d_scan_cert.json`](records/scan_certs/w2_twin_plus_1000d_scan_cert.json) | `a97fcf0ac306e1ae` |
| `TV4-01` | `twin-v4` | $a \in [4, 5000]$ | **CLOSED (Exhaustive)** | 0 | [`records/scan_certs/w3_twin_v4_4_5000_scan_cert.json`](records/scan_certs/w3_twin_v4_4_5000_scan_cert.json) | `a7068dbf48d39c0d` |
| `BT-01` | `bitwin` ($L=2$) | $a \in [4, 5000]$ | **CLOSED (Exhaustive)** | 0 | [`records/scan_certs/w3_bitwin_L2_4_5000_scan_cert.json`](records/scan_certs/w3_bitwin_L2_4_5000_scan_cert.json) | `8a5dd9a43eaba36b` |
| `SGM-01` | `sg-mirror` | $a \in [4, 4000]$ | **CLOSED (Exhaustive)** | 0 | [`records/scan_certs/w3_sg_mirror_4_4000_scan_cert.json`](records/scan_certs/w3_sg_mirror_4_4000_scan_cert.json) | `bcf65f27668896f4` |
| `CC1L3-01` | `cc1` ($L=3$) | $a \in [4, 3000]$ | **CLOSED (Exhaustive)** | 0 | [`records/scan_certs/w3_cc1_L3_4_3000_scan_cert.json`](records/scan_certs/w3_cc1_L3_4_3000_scan_cert.json) | `b72e30524e520cb2` |
| `CC2L3-01` | `cc2` ($L=3$) | $a \in [4, 3000]$ | **CLOSED (Exhaustive)** | 0 | [`records/scan_certs/w3_cc2_L3_4_3000_scan_cert.json`](records/scan_certs/w3_cc2_L3_4_3000_scan_cert.json) | `17c1eaa50cb11aa2` |
| `RAY-01` | 1D Rays ($\delta=1,2$) | $b \in [1, 15000]$ | **CLOSED ($>9{,}032$d)** | 4 / 3 / 2 | [`records/scan_certs/w3_near_palindrome_rays_15000.json`](records/scan_certs/w3_near_palindrome_rays_15000.json) | `a7fd84e5...` / `7b3134da...` / `66e3d736...` |

## Open Frontier Sectors (Ready to Claim!)

| Sector ID | Mode | Range | Target / Scientific Objective | Suggested Command |
| :--- | :--- | :--- | :--- | :--- |
| **`M-03`** | `-1` | $a \in [6501, 8000]$ | First 2,000+ digit bilaterally proven binary emirp (includes resonant $a=7919$) | `--mode -1 --a-start 8000 --a-end 6501 --resume` |
| **`M-04`** | `-1` | $a \in [8001, 10000]$ | 2,400–3,010 digit Mode `-1` frontier (resonant $a=9359$) | `--mode -1 --a-start 10000 --a-end 8001 --resume` |
| **`M-05`** | `-1` | $a \in [10001, 12000]$ | Super-shielded flagship floor $a=11519$ (3,468d, score 19.21, 29 primes blocked!) | `--mode -1 --a-start 12000 --a-end 10001 --resonant-mod 60 --resume` |
| **`P-03`** | `+1` | $a \in [6001, 8500]$ | First 1,800–2,550 digit Mode `+1` mirror trinomial | `--mode +1 --a-start 8500 --a-end 6001 --resume` |
| **`G2K-3K`** | `goldbach-2k` | $k \in [10000, 10030]$ | First **3,000+ digit** Carry-Free Goldbach on $2^k$ | `--mode goldbach-2k --a-start 10030 --a-end 10000 --max-hits 1 --resume` |
| **`GB-02`** | `goldbach` | $a \in [5001, 7000]$ | First 1,500–2,100 digit vertical Goldbach $R_+ + R_- = 3\cdot 2^a$ | `--mode goldbach --a-start 7000 --a-end 5001 --max-hits 1 --resume` |
| **`TP-02`** | `twin+` | $a \in [5501, 7500]$ | First 1,650+ digit sparse `twin+` pair | `--mode twin+ --a-start 7500 --a-end 5501 --max-hits 1 --resume` |
| **`AM-02`** | `antisense-` | $a \in [5501, 7500]$ | First 1,650+ digit `antisense-` pair | `--mode antisense- --a-start 7500 --a-end 5501 --max-hits 1 --resume` |
| **`V4-02`** | `v4` | $a \in [10001, 15000]$ | Push $V_4$ quartet uniqueness past $2^{15001}$ (>4,515 digits) | `--mode v4 --a-start 15000 --a-end 10001 --max-hits 0 --resume` |
| **`RAY-02`** | 1D Rays | $b \in [15001, 25000]$ | Push near-palindrome 1D rays to $a \le 50{,}002$ (>15,050 digits) | `near_palindrome_ray_hunter.py --ray all --b-min 15001 --b-max 25000` |
