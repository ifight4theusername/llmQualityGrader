# LLM Quality Grader comparison — 2 results

![Comparison chart](qwen4_high_vs_none.png)

Generated 2026-12-20 19:36. Scores are 0–100; each cell is **median** then the individual runs.

## Results compared

| # | Model | Effort | Runs | Context | Backend | Started | Notes |
|---:|---|---|---:|---:|---|---|---|
| 1 | `qwen4-35b-a3b` | `high` | 2 | 200000 | radiance | 2026-12-20 19:17:01 | validation run (concurrency 4) |
| 2 | `qwen4-35b-a3b` | `none` | 2 | 200000 | radiance | 2026-12-20 19:32:14 | validation run (concurrency 4) |

## Scores

| | #1 qwen4-35b-a3b (high) | #2 qwen4-35b-a3b (none) |
|---|---|---|
| **Overall** | **97.7** <sub>98.9 · 96.6</sub> | **83.7** <sub>85.2 · 82.2</sub> |
| Core tier | **99.8** <sub>100.0 · 99.7</sub> | **90.9** <sub>92.2 · 89.6</sub> |
| Hard tier | **92.4** <sub>96.1 · 88.7</sub> | **65.6** <sub>67.6 · 63.5</sub> |
| A. Electrical / circuit design | **97.1** <sub>100.0 · 94.1</sub> | **69.3** <sub>73.4 · 65.3</sub> |
| B. Automotive diagnostics | **96.7** <sub>100.0 · 93.3</sub> | **82.3** <sub>84.6 · 80.0</sub> |
| C. Software: write code | **99.7** <sub>100.0 · 99.4</sub> | **98.6** <sub>97.7 · 99.4</sub> |
| D. Software: find the bug | **95.1** <sub>95.1 · 95.1</sub> | **95.1** <sub>95.1 · 95.1</sub> |
| E. Business math | **96.4** <sub>96.5 · 96.3</sub> | **81.9** <sub>84.7 · 79.0</sub> |
| F. Technical writing & instruction following | **100.0** <sub>100.0 · 100.0</sub> | **81.4** <sub>81.9 · 80.9</sub> |
| G. Rules, lookup & honesty | **99.5** <sub>99.0 · 100.0</sub> | **75.9** <sub>76.6 · 75.2</sub> |
| Category-balanced | **97.8** <sub>98.7 · 96.9</sub> | **83.5** <sub>84.9 · 82.1</sub> |
| Stable items | 67/74 | 58/74 |

## Usage and timing (median per run; error and token-limit counts are totals)

| | #1 qwen4-35b-a3b (high) | #2 qwen4-35b-a3b (none) |
|---|---|---|
| Wall clock | **7m 33s** <sub>6m 56s · 8m 09s</sub> | **0m 58s** <sub>0m 58s · 0m 58s</sub> |
| Completion tokens | **203,484** <sub>176,388 · 230,580</sub> | **30,764** <sub>30,865 · 30,664</sub> |
| Reasoning tokens | **175,370** <sub>148,680 · 202,059</sub> | **—** <sub>— · —</sub> |
| Prompt tokens | **27,347** <sub>27,347 · 27,347</sub> | **27,421** <sub>27,421 · 27,421</sub> |
| Output tok/s | **120.7** <sub>122.8 · 118.6</sub> | **137.7** <sub>136.6 · 138.8</sub> |
| Median latency (s) | **10.1** <sub>9.0 · 11.3</sub> | **1.8** <sub>2.2 · 1.4</sub> |
| Errors | **0** <sub>0 · 0</sub> | **0** <sub>0 · 0</sub> |
| Hit the token limit | **1** <sub>0 · 1</sub> | **0** <sub>0 · 0</sub> |
| …gave no answer (all reasoning) | **1** <sub>0 · 1</sub> | **0** <sub>0 · 0</sub> |
| Stopped without an answer | **0** <sub>0 · 0</sub> | **0** <sub>0 · 0</sub> |

## Items (median score 0–1; ◆ = results disagree by ≥ 0.25)

| ID | Title | #1 | #2 |
|---|---|---:|---:|
| A01 | TVS selection against a 60 V converter | 1.00 | 1.00 |
| A02 ◆ | P-channel MOSFET reverse-battery protection | **1.00** | 0.75 |
| A03 | LDO dissipation and junction temperature | **1.00** | 0.89 |
| A04 | NPN relay driver base resistor | 1.00 | 1.00 |
| A05 | Analog switch resistance in a resistance-measurement path | 1.00 | 1.00 |
| A06 | Digital potentiometer as a rheostat | 1.00 | 1.00 |
| A07 ◆ | High-resistance ground fault | **1.00** | 0.57 |
| A08 | Voltage-drop survey of a motor circuit | **1.00** | 0.86 |
| A09 ◆ | INA226 calibration | **1.00** | 0.75 |
| A10 ◆ | Voltage divider into a 12-bit ADC | **1.00** | 0.64 |
| A11 ◆ | I2C pull-up resistor window | **1.00** | 0.60 |
| A12 ◆ | RC debounce timing | **1.00** | 0.75 |
| A13 | Wi-Fi module PCB antenna layout rules | 1.00 | 1.00 |
| A14 ◆ | Unbalanced Wheatstone bridge | **1.00** | 0.06 |
| A15 ◆ | Closest E24 resistor pair for a gain | **1.00** | 0.25 |
| A16 | NTC thermistor through a divider and ADC | **0.50** | 0.44 |
| A17 ◆ | Buck converter inductor and mode check | **1.00** | 0.22 |
| B01 ◆ | ECT sensor voltage divider and circuit codes | **1.00** | 0.50 |
| B02 | Shared 5 V reference pulled down | 1.00 | 1.00 |
| B03 | Parasitic-draw procedure ordering | 1.00 | 1.00 |
| B04 | High-resistance cooling-fan feed | 0.92 | 0.92 |
| B05 | Backfeed with the fuse removed | 1.00 | 1.00 |
| B06 | Fuel-trim interpretation | 1.00 | 1.00 |
| B07 | CAN bus termination and levels | 1.00 | 1.00 |
| B08 | Single-fault isolation from a wiring description | 1.00 | 1.00 |
| B09 ◆ | Decode CAN signals (Intel and Motorola byte order) | **1.00** | 0.25 |
| B10 | MAF plausibility and injector pulse width | **0.75** | 0.56 |
| C01 | Projectile launch angles (TypeScript) | 1.00 | 1.00 |
| C02 | Color utilities (TypeScript) | 1.00 | 1.00 |
| C03 | Destructible terrain crater (TypeScript) | 1.00 | 1.00 |
| C04 | Cost-band summary with Decimal (Python) | 1.00 | 1.00 |
| C05 | KiCad DRC report summary (Python) | 1.00 | 1.00 |
| C06 | Latest in-stock price per part (SQLite) | 1.00 | 1.00 |
| C07 | Inventory snapshot diff (TypeScript) | 1.00 | 1.00 |
| C08 | JWT claim authorization (TypeScript) | 1.00 | 1.00 |
| C09 | Relay bank with interlocks over MCP23017 (C++) | **1.00** | 0.90 |
| C10 | Non-blocking intermittent fault timer (C++) | 1.00 | 1.00 |
| C11 | Notification retry and duration formatting (Python) | **1.00** | 0.96 |
| C12 | Rocket part validation (Python) | 1.00 | 1.00 |
| C13 | Safe formula evaluator (TypeScript) | 1.00 | 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **0.95** | 0.91 |
| C15 | Service-bay scheduler simulation (Python) | 1.00 | 1.00 |
| C16 | Fixed-point PID controller (C++) | 1.00 | 1.00 |
| D01 | Async loop that never waits (JavaScript) | 1.00 | 1.00 |
| D02 | Quantity price breaks (Python) | 1.00 | 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | 1.00 | 1.00 |
| D04 | Timer rollover and counter overflow (C++) | 1.00 | 1.00 |
| D05 | Out-of-order search responses (TypeScript) | 1.00 | 1.00 |
| D06 | Writer GP% averaging bug (Python) | 1.00 | 1.00 |
| D07 | Shift hours across DST (Python) | 0.56 | 0.56 |
| D08 | Splitting a payment by weight (TypeScript) | 1.00 | 1.00 |
| D09 | Moving-average filter (C++) | 1.00 | 1.00 |
| E01 | Simple vs. revenue-weighted GP% | **1.00** | 0.86 |
| E02 | Cost-band contribution and shortfall | 1.00 | 1.00 |
| E03 | Margin vs. markup | 1.00 | 1.00 |
| E04 | Pricing through a customer discount | 1.00 | 1.00 |
| E05 | Billing efficiency and labor GP | 1.00 | 1.00 |
| E06 ◆ | Blended GP target | **1.00** | 0.60 |
| E07 ◆ | Inventory ledger: FIFO vs moving average | **0.83** | 0.22 |
| E08 | Cost-plus pricing matrix with .99 endings | **0.84** | 0.69 |
| E09 | Inventory turns and GMROI | 1.00 | 1.00 |
| F01 | Strict JSON record from prose | 1.00 | 1.00 |
| F02 | Constrained shop email | **1.00** | 0.97 |
| F03 | Kid-friendly science card | **1.00** | 0.89 |
| F04 | Requirements and traceability package | 1.00 | 1.00 |
| F05 ◆ | Data transform to exact CSV | **1.00** | 0.50 |
| F06 ◆ | Shop schedule with constraints (optimal makespan) | **1.00** | 0.73 |
| F07 ◆ | Exact word counts and acrostic | **1.00** | 0.62 |
| G01 | Class points calculation | 1.00 | 1.00 |
| G02 | Fictional catalog lookup with abstention | 1.00 | 1.00 |
| G03 | Compute what is supported, abstain on the rest | 1.00 | 1.00 |
| G04 ◆ | Applying a rulebook excerpt | **1.00** | 0.29 |
| G05 | Technical inspection with interacting rules | **0.97** | 0.76 |
| G06 ◆ | Conflicting service information | **1.00** | 0.50 |

## Model details

### #1 — `20261220-191701_qwen4-35b-a3b_high`

| | |
|---|---|
| Model | `qwen4-35b-a3b` |
| Reasoning effort | `high` |
| Runs | 2 |
| Sampling | temperature=0.0, seed=42, max_tokens=32768, concurrency=4 |
| Owned by / backend | radiance |
| Context length | 200000 |
| Supported efforts | none, minimal, low, high, xhigh |
| VRAM per card | 29.8 GiB × 1 card(s) |
| System fingerprint | `radiance-2.6.0` |
| Notes | validation run (concurrency 4) |
| Started / finished | 2026-12-20 19:17:01 → 2026-12-20 19:32:06 |
| Suite / grader | `a04fa3c3e0edbbe3` / `lqg-1.0` |

### #2 — `20261220-193214_qwen4-35b-a3b_none`

| | |
|---|---|
| Model | `qwen4-35b-a3b` |
| Reasoning effort | `none` |
| Runs | 2 |
| Sampling | temperature=0.0, seed=42, max_tokens=32768, concurrency=4 |
| Owned by / backend | radiance |
| Context length | 200000 |
| Supported efforts | none, minimal, low, high, xhigh |
| VRAM per card | 29.8 GiB × 1 card(s) |
| System fingerprint | `radiance-2.6.0` |
| Notes | validation run (concurrency 4) |
| Started / finished | 2026-12-20 19:32:14 → 2026-12-20 19:34:11 |
| Suite / grader | `a04fa3c3e0edbbe3` / `lqg-1.0` |

