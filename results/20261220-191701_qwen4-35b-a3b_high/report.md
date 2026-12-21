# LLM Quality Grader report — qwen4-35b-a3b · effort `high` · 2 run(s)

![Result card](card.png)

> **Notes:** validation run (concurrency 4)

## Model and run details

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

## Scores (0–100) — median and each run (run 1 · run 2 · …)

| Category | Items | Median | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 74 | **97.7** | 98.9 · 96.6 | 2.3 |
| Core tier | 53 | **99.8** | 100.0 · 99.7 | 0.3 |
| Hard tier | 21 | **92.4** | 96.1 · 88.7 | 7.4 |
| A. Electrical / circuit design | 17 | **97.1** | 100.0 · 94.1 | 5.9 |
| B. Automotive diagnostics | 10 | **96.7** | 100.0 · 93.3 | 6.7 |
| C. Software: write code | 16 | **99.7** | 100.0 · 99.4 | 0.6 |
| D. Software: find the bug | 9 | **95.1** | 95.1 · 95.1 | 0.0 |
| E. Business math | 9 | **96.4** | 96.5 · 96.3 | 0.2 |
| F. Technical writing & instruction following | 7 | **100.0** | 100.0 · 100.0 | 0.0 |
| G. Rules, lookup & honesty | 6 | **99.5** | 99.0 · 100.0 | 1.0 |
| Category-balanced mean | 74 | **97.8** | 98.7 · 96.9 | 1.8 |

Items with an identical score in every run: **67/74**

## Usage and timing

| Metric | Median (counts: total) | Per run |
|---|---:|---|
| Wall clock | **7m 33s** | 6m 56s · 8m 09s |
| Summed request time | **28m 10s** | 23m 57s · 32m 24s |
| Completion tokens | **203,484** | 176,388 · 230,580 |
| …of which reasoning | **175,370** | 148,680 · 202,059 |
| Prompt tokens | **27,347** | 27,347 · 27,347 |
| Output tokens/s (completion ÷ request time) | **120.7** | 122.8 · 118.6 |
| Median request latency (s) | **10.1** | 9.0 · 11.3 |
| Request errors | **0** | 0 · 0 |
| Hit the token limit | **1** | 0 · 1 |
| …of which gave no answer (all reasoning) | **1** | 0 · 1 |
| Stopped without an answer | **0** | 0 · 0 |

## Missing or cut-off answers (max_tokens = 32768)

These lose points because of the token limit or an empty reply, not necessarily because of a wrong answer. For token-limit cases, try a higher `--max-tokens` or a lower reasoning level.

| Item | Run | Output tokens | What happened |
|---|---:|---:|---|
| A16 | 2 | 32,768 | token limit reached while still reasoning, no answer written |

## Items (score 0–1)

| ID | Title | Median | Per run |
|---|---|---:|---|
| A01 | TVS selection against a 60 V converter | **1.00** | 1.00 · 1.00 |
| A02 | P-channel MOSFET reverse-battery protection | **1.00** | 1.00 · 1.00 |
| A03 | LDO dissipation and junction temperature | **1.00** | 1.00 · 1.00 |
| A04 | NPN relay driver base resistor | **1.00** | 1.00 · 1.00 |
| A05 | Analog switch resistance in a resistance-measurement path | **1.00** | 1.00 · 1.00 |
| A06 | Digital potentiometer as a rheostat | **1.00** | 1.00 · 1.00 |
| A07 | High-resistance ground fault | **1.00** | 1.00 · 1.00 |
| A08 | Voltage-drop survey of a motor circuit | **1.00** | 1.00 · 1.00 |
| A09 | INA226 calibration | **1.00** | 1.00 · 1.00 |
| A10 | Voltage divider into a 12-bit ADC | **1.00** | 1.00 · 1.00 |
| A11 | I2C pull-up resistor window | **1.00** | 1.00 · 1.00 |
| A12 | RC debounce timing | **1.00** | 1.00 · 1.00 |
| A13 | Wi-Fi module PCB antenna layout rules | **1.00** | 1.00 · 1.00 |
| A14 | Unbalanced Wheatstone bridge | **1.00** | 1.00 · 1.00 |
| A15 | Closest E24 resistor pair for a gain | **1.00** | 1.00 · 1.00 |
| A16 | NTC thermistor through a divider and ADC | **0.50** | 1.00 · 0.00 |
| A17 | Buck converter inductor and mode check | **1.00** | 1.00 · 1.00 |
| B01 | ECT sensor voltage divider and circuit codes | **1.00** | 1.00 · 1.00 |
| B02 | Shared 5 V reference pulled down | **1.00** | 1.00 · 1.00 |
| B03 | Parasitic-draw procedure ordering | **1.00** | 1.00 · 1.00 |
| B04 | High-resistance cooling-fan feed | **0.92** | 1.00 · 0.83 |
| B05 | Backfeed with the fuse removed | **1.00** | 1.00 · 1.00 |
| B06 | Fuel-trim interpretation | **1.00** | 1.00 · 1.00 |
| B07 | CAN bus termination and levels | **1.00** | 1.00 · 1.00 |
| B08 | Single-fault isolation from a wiring description | **1.00** | 1.00 · 1.00 |
| B09 | Decode CAN signals (Intel and Motorola byte order) | **1.00** | 1.00 · 1.00 |
| B10 | MAF plausibility and injector pulse width | **0.75** | 1.00 · 0.50 |
| C01 | Projectile launch angles (TypeScript) | **1.00** | 1.00 · 1.00 |
| C02 | Color utilities (TypeScript) | **1.00** | 1.00 · 1.00 |
| C03 | Destructible terrain crater (TypeScript) | **1.00** | 1.00 · 1.00 |
| C04 | Cost-band summary with Decimal (Python) | **1.00** | 1.00 · 1.00 |
| C05 | KiCad DRC report summary (Python) | **1.00** | 1.00 · 1.00 |
| C06 | Latest in-stock price per part (SQLite) | **1.00** | 1.00 · 1.00 |
| C07 | Inventory snapshot diff (TypeScript) | **1.00** | 1.00 · 1.00 |
| C08 | JWT claim authorization (TypeScript) | **1.00** | 1.00 · 1.00 |
| C09 | Relay bank with interlocks over MCP23017 (C++) | **1.00** | 1.00 · 1.00 |
| C10 | Non-blocking intermittent fault timer (C++) | **1.00** | 1.00 · 1.00 |
| C11 | Notification retry and duration formatting (Python) | **1.00** | 1.00 · 1.00 |
| C12 | Rocket part validation (Python) | **1.00** | 1.00 · 1.00 |
| C13 | Safe formula evaluator (TypeScript) | **1.00** | 1.00 · 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **0.95** | 1.00 · 0.91 |
| C15 | Service-bay scheduler simulation (Python) | **1.00** | 1.00 · 1.00 |
| C16 | Fixed-point PID controller (C++) | **1.00** | 1.00 · 1.00 |
| D01 | Async loop that never waits (JavaScript) | **1.00** | 1.00 · 1.00 |
| D02 | Quantity price breaks (Python) | **1.00** | 1.00 · 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | **1.00** | 1.00 · 1.00 |
| D04 | Timer rollover and counter overflow (C++) | **1.00** | 1.00 · 1.00 |
| D05 | Out-of-order search responses (TypeScript) | **1.00** | 1.00 · 1.00 |
| D06 | Writer GP% averaging bug (Python) | **1.00** | 1.00 · 1.00 |
| D07 | Shift hours across DST (Python) | **0.56** | 0.56 · 0.56 |
| D08 | Splitting a payment by weight (TypeScript) | **1.00** | 1.00 · 1.00 |
| D09 | Moving-average filter (C++) | **1.00** | 1.00 · 1.00 |
| E01 | Simple vs. revenue-weighted GP% | **1.00** | 1.00 · 1.00 |
| E02 | Cost-band contribution and shortfall | **1.00** | 1.00 · 1.00 |
| E03 | Margin vs. markup | **1.00** | 1.00 · 1.00 |
| E04 | Pricing through a customer discount | **1.00** | 1.00 · 1.00 |
| E05 | Billing efficiency and labor GP | **1.00** | 1.00 · 1.00 |
| E06 | Blended GP target | **1.00** | 1.00 · 1.00 |
| E07 | Inventory ledger: FIFO vs moving average | **0.83** | 1.00 · 0.67 |
| E08 | Cost-plus pricing matrix with .99 endings | **0.84** | 0.69 · 1.00 |
| E09 | Inventory turns and GMROI | **1.00** | 1.00 · 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 · 1.00 |
| F02 | Constrained shop email | **1.00** | 1.00 · 1.00 |
| F03 | Kid-friendly science card | **1.00** | 1.00 · 1.00 |
| F04 | Requirements and traceability package | **1.00** | 1.00 · 1.00 |
| F05 | Data transform to exact CSV | **1.00** | 1.00 · 1.00 |
| F06 | Shop schedule with constraints (optimal makespan) | **1.00** | 1.00 · 1.00 |
| F07 | Exact word counts and acrostic | **1.00** | 1.00 · 1.00 |
| G01 | Class points calculation | **1.00** | 1.00 · 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 · 1.00 |
| G03 | Compute what is supported, abstain on the rest | **1.00** | 1.00 · 1.00 |
| G04 | Applying a rulebook excerpt | **1.00** | 1.00 · 1.00 |
| G05 | Technical inspection with interacting rules | **0.97** | 0.94 · 1.00 |
| G06 | Conflicting service information | **1.00** | 1.00 · 1.00 |

## What was missed (check or test name × number of runs it failed in)

- **A16**: code_at_80c int 3633 ×1; r_at_80c_ohms num 1270.3202348436205 ±1.0 or ±0.1% ×1; r_ntc_ohms num 5082.8729281767955 ±1.0 or ±0.1% ×1; self_heat_error_c num 0.1815 ±0.001 or ±0.1% ×1; self_heat_power_mw num 0.27225 ±0.001 or ±0.1% ×1; temp_c num 41.04884974563316 ±0.05 or ±0.1% ×1; … +1 more
- **B04**: next_step enum 'LOADED_VOLTAGE_DROP_BY_SEGMENT' ×1
- **B10**: fuel_flow_gps num 0.9659863945578231 ±0.001 or ±0.1% ×1; fuel_per_cylinder_event_mg num 11.591836734693878 ±0.05 or ±0.1% ×1; injector_duty_pct num 7.832322118036404 ±0.05 or ±0.1% ×1; injector_pulse_width_ms num 3.7595146166574738 ±0.005 or ±0.1% ×1
- **C14**: multi_frame ×1
- **D07**: ambiguous_time_uses_first_occurrence ×2; fall_back_is_longer ×2; multi_day_counts_days ×2; spring_forward_is_shorter ×2
- **E07**: avg_cogs num 2039.6009615384617 ±0.01 ×1; cogs_difference num 10.399038461538339 ±0.01 ×1
- **E08**: gp_pct num 37.37 ±0.01 ×1; lines[line=L2].unit_retail num 12.99 ±0.001 ×1; total_retail num 1826.83 ±0.01 ×1
- **G05**: cars.22.penalty_s num 20 ±0.001 ×1; cars.8.penalty_s num 15 ±0.001 ×1
