# LLM Quality Grader report — muse-glimmer-1.5 · effort `default` · 3 run(s)

![Result card](card.png)

> **Notes:** keptn/muse-glimmer-1.5-30b-ktq

## Model and run details

| | |
|---|---|
| Model | `muse-glimmer-1.5` |
| Reasoning effort | `server default` |
| Runs | 3 |
| Sampling | server max tokens 65536 · temp 1.0 · top_k 64 · top_p 0.95 (server defaults) |
| Request limits | max_tokens=65536, concurrency=4 |
| Owned by / backend | radiance |
| Context length | 1048576 |
| Supported efforts | none, minimal, low, medium, high, xhigh |
| VRAM per card | 29.5 GiB × 1 card(s) |
| System fingerprint | `radiance-2.11.0` |
| Notes | keptn/muse-glimmer-1.5-30b-ktq |
| Started / finished | 2026-12-22 17:34:03 → 2026-12-22 19:56:47 |
| Suite / grader | `8762012b05760d7f` / `lqg-1.0` |

## Scores (0–100) — average and each run (run 1 · run 2 · …)

| Category | Items | Average | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 92 | **96.7** | 96.0 · 95.8 · 98.2 | 2.4 |
| Core tier | 53 | **99.7** | 99.9 · 99.4 · 99.7 | 0.5 |
| Hard tier | 21 | **97.3** | 96.9 · 97.4 · 97.7 | 0.8 |
| Ultra tier (all-or-nothing) | 18 | **87.0** | 83.3 · 83.3 · 94.4 | 11.1 |
| A. Electrical / circuit design | 20 | **92.7** | 90.0 · 94.4 · 93.7 | 4.4 |
| B. Automotive diagnostics | 12 | **100.0** | 100.0 · 100.0 · 100.0 | 0.0 |
| C. Software: write code | 20 | **99.7** | 99.5 · 100.0 · 99.5 | 0.5 |
| D. Software: find the bug | 12 | **100.0** | 100.0 · 100.0 · 100.0 | 0.0 |
| E. Business math | 11 | **92.1** | 94.5 · 84.3 · 97.4 | 13.1 |
| F. Technical writing & instruction following | 9 | **92.6** | 88.9 · 88.9 · 100.0 | 11.1 |
| G. Rules, lookup & honesty | 8 | **100.0** | 100.0 · 100.0 · 100.0 | 0.0 |
| Category-balanced mean | 92 | **96.7** | 96.1 · 95.4 · 98.7 | 3.3 |

Items with an identical score in every run: **81/92**

## Usage and timing

| Metric | Average (counts: total) | Per run |
|---|---:|---|
| Wall clock | **47m 34s** | 47m 56s · 45m 51s · 48m 56s |
| Summed request time | **3h 01m 14s** | 3h 00m 54s · 2h 50m 37s · 3h 12m 11s |
| Completion tokens | **553,351** | 570,623 · 537,094 · 552,336 |
| …of which reasoning | **522,410** | 540,292 · 506,348 · 520,589 |
| Prompt tokens | **47,762** | 47,762 · 47,762 · 47,762 |
| Output tokens/s (completion ÷ request time) | **51.0** | 52.6 · 52.5 · 47.9 |
| Typical request time (s) | **50.9** | 50.2 · 49.9 · 52.7 |
| Request errors | **0** | 0 · 0 · 0 |
| Hit the token limit | **0** | 0 · 0 · 0 |
| …of which gave no answer (all reasoning) | **0** | 0 · 0 · 0 |
| Stopped without an answer | **0** | 0 · 0 · 0 |
| Tried to call a tool | **0** | 0 · 0 · 0 |

## Items (score 0–1)

| ID | Title | Average | Per run |
|---|---|---:|---|
| A01 | TVS selection against a 60 V converter | **1.00** | 1.00 · 1.00 · 1.00 |
| A02 | P-channel MOSFET reverse-battery protection | **1.00** | 1.00 · 1.00 · 1.00 |
| A03 | LDO dissipation and junction temperature | **1.00** | 1.00 · 1.00 · 1.00 |
| A04 | NPN relay driver base resistor | **1.00** | 1.00 · 1.00 · 1.00 |
| A05 | Analog switch resistance in a resistance-measurement path | **1.00** | 1.00 · 1.00 · 1.00 |
| A06 | Digital potentiometer as a rheostat | **1.00** | 1.00 · 1.00 · 1.00 |
| A07 | High-resistance ground fault | **1.00** | 1.00 · 1.00 · 1.00 |
| A08 | Voltage-drop survey of a motor circuit | **1.00** | 1.00 · 1.00 · 1.00 |
| A09 | INA226 calibration | **1.00** | 1.00 · 1.00 · 1.00 |
| A10 | Voltage divider into a 12-bit ADC | **0.95** | 1.00 · 1.00 · 0.86 |
| A11 | I2C pull-up resistor window | **1.00** | 1.00 · 1.00 · 1.00 |
| A12 | RC debounce timing | **1.00** | 1.00 · 1.00 · 1.00 |
| A13 | Wi-Fi module PCB antenna layout rules | **0.96** | 1.00 · 0.88 · 1.00 |
| A14 | Unbalanced Wheatstone bridge | **1.00** | 1.00 · 1.00 · 1.00 |
| A15 | Closest E24 resistor pair for a gain | **1.00** | 1.00 · 1.00 · 1.00 |
| A16 | NTC thermistor through a divider and ADC | **0.96** | 1.00 · 1.00 · 0.89 |
| A17 | Buck converter inductor and mode check | **1.00** | 1.00 · 1.00 · 1.00 |
| A18 | Five-node network with a dependent source | **1.00** | 1.00 · 1.00 · 1.00 |
| A19 | Three CRCs over one frame | **0.00** | 0.00 · 0.00 · 0.00 |
| A20 | Oscillator with a switched charge path and a supply step | **0.67** | 0.00 · 1.00 · 1.00 |
| B01 | ECT sensor voltage divider and circuit codes | **1.00** | 1.00 · 1.00 · 1.00 |
| B02 | Shared 5 V reference pulled down | **1.00** | 1.00 · 1.00 · 1.00 |
| B03 | Parasitic-draw procedure ordering | **1.00** | 1.00 · 1.00 · 1.00 |
| B04 | High-resistance cooling-fan feed | **1.00** | 1.00 · 1.00 · 1.00 |
| B05 | Backfeed with the fuse removed | **1.00** | 1.00 · 1.00 · 1.00 |
| B06 | Fuel-trim interpretation | **1.00** | 1.00 · 1.00 · 1.00 |
| B07 | CAN bus termination and levels | **1.00** | 1.00 · 1.00 · 1.00 |
| B08 | Single-fault isolation from a wiring description | **1.00** | 1.00 · 1.00 · 1.00 |
| B09 | Decode CAN signals (Intel and Motorola byte order) | **1.00** | 1.00 · 1.00 · 1.00 |
| B10 | MAF plausibility and injector pulse width | **1.00** | 1.00 · 1.00 · 1.00 |
| B11 | Ravigneaux gearset ratios and element speeds | **1.00** | 1.00 · 1.00 · 1.00 |
| B12 | Three simultaneous faults from voltage readings | **1.00** | 1.00 · 1.00 · 1.00 |
| C01 | Projectile launch angles (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C02 | Color utilities (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C03 | Destructible terrain crater (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C04 | Cost-band summary with Decimal (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C05 | KiCad DRC report summary (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C06 | Latest in-stock price per part (SQLite) | **1.00** | 1.00 · 1.00 · 1.00 |
| C07 | Inventory snapshot diff (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C08 | JWT claim authorization (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C09 | Relay bank with interlocks over MCP23017 (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C10 | Non-blocking intermittent fault timer (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C11 | Notification retry and duration formatting (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C12 | Rocket part validation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C13 | Safe formula evaluator (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **0.94** | 0.91 · 1.00 · 0.91 |
| C15 | Service-bay scheduler simulation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C16 | Fixed-point PID controller (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C17 | Spreadsheet engine with cycles (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C18 | Recurring schedule expansion (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C19 | Aligned memory pool with resize (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C20 | Last-in first-out stock costing (SQL) | **1.00** | 1.00 · 1.00 · 1.00 |
| D01 | Async loop that never waits (JavaScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D02 | Quantity price breaks (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D04 | Timer rollover and counter overflow (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D05 | Out-of-order search responses (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D06 | Writer GP% averaging bug (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D07 | Shift hours across DST (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D08 | Splitting a payment by weight (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D09 | Moving-average filter (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D10 | Async cache with races (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D11 | Streaming CSV parser (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D12 | Serial packet decoder that loses sync (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| E01 | Simple vs. revenue-weighted GP% | **1.00** | 1.00 · 1.00 · 1.00 |
| E02 | Cost-band contribution and shortfall | **0.98** | 0.95 · 1.00 · 1.00 |
| E03 | Margin vs. markup | **1.00** | 1.00 · 1.00 · 1.00 |
| E04 | Pricing through a customer discount | **1.00** | 1.00 · 1.00 · 1.00 |
| E05 | Billing efficiency and labor GP | **0.94** | 1.00 · 0.83 · 1.00 |
| E06 | Blended GP target | **1.00** | 1.00 · 1.00 · 1.00 |
| E07 | Inventory ledger: FIFO vs moving average | **0.63** | 0.44 · 0.44 · 1.00 |
| E08 | Cost-plus pricing matrix with .99 endings | **1.00** | 1.00 · 1.00 · 1.00 |
| E09 | Inventory turns and GMROI | **0.90** | 1.00 · 1.00 · 0.71 |
| E10 | Loan schedule with a rate change and a missed payment | **0.67** | 1.00 · 0.00 · 1.00 |
| E11 | Most profitable order under constraints | **1.00** | 1.00 · 1.00 · 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 · 1.00 · 1.00 |
| F02 | Constrained shop email | **1.00** | 1.00 · 1.00 · 1.00 |
| F03 | Kid-friendly science card | **1.00** | 1.00 · 1.00 · 1.00 |
| F04 | Requirements and traceability package | **1.00** | 1.00 · 1.00 · 1.00 |
| F05 | Data transform to exact CSV | **1.00** | 1.00 · 1.00 · 1.00 |
| F06 | Shop schedule with constraints (optimal makespan) | **1.00** | 1.00 · 1.00 · 1.00 |
| F07 | Exact word counts and acrostic | **1.00** | 1.00 · 1.00 · 1.00 |
| F08 | Character-exact acrostic instructions | **0.33** | 0.00 · 0.00 · 1.00 |
| F09 | Shortest project schedule with shared resources | **1.00** | 1.00 · 1.00 · 1.00 |
| G01 | Class points calculation | **1.00** | 1.00 · 1.00 · 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 · 1.00 · 1.00 |
| G03 | Compute what is supported, abstain on the rest | **1.00** | 1.00 · 1.00 · 1.00 |
| G04 | Applying a rulebook excerpt | **1.00** | 1.00 · 1.00 · 1.00 |
| G05 | Technical inspection with interacting rules | **1.00** | 1.00 · 1.00 · 1.00 |
| G06 | Conflicting service information | **1.00** | 1.00 · 1.00 · 1.00 |
| G07 | Championship standings under a full rulebook | **1.00** | 1.00 · 1.00 · 1.00 |
| G08 | True, false or cannot be determined | **1.00** | 1.00 · 1.00 · 1.00 |

## What was missed (check or test name × number of runs it failed in)

- **A10**: adc_code_at_12v int 3237 ×1
- **A13**: S8 classified correct ×1
- **A16**: r_ntc_ohms num 5082.8729281767955 ±1.0 or ±0.1% ×1
- **A19**: crc16_ccitt enum '9319' ×3; crc16_modbus enum '0ADF' ×3
- **A20**: charge3_end_ms num 49.30818494034906 ±0.005 or ±0.4% ×1; charge6_end_ms num 139.37939201991156 ±0.005 or ±0.4% ×1; v_at_120ms num 4.125396928757191 ±0.005 or ±0.4% ×1; v_at_60ms num 2.64336743522176 ±0.005 or ±0.4% ×1
- **C14**: multi_frame ×2
- **E02**: bands[band=B5].gp_pct num 27.07239819004525 ±0.01 ×1
- **E05**: effective_rate_per_worked_hour num 171.66666666666666 ±0.01 ×1
- **E07**: avg_cogs num 2039.6009615384617 ±0.01 ×2; avg_ending_value num 330.39903846153857 ±0.01 ×2; cogs_difference num 10.399038461538339 ±0.01 ×2
- **E09**: days_of_supply num 84.11326364428284 ±0.01 ×1; turns num 4.339386966883064 ±0.001 ×1
- **E10**: balance_after_month_16 num 27785.34 ±0.004 ×1; second_payment num 1391.76 ±0.004 ×1
- **F08**: the letter s never appears ×2
