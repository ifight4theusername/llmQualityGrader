# LLM Quality Grader report — inkling2-mini · effort `default` · 1 run(s)

![Result card](card.png)

> **Notes:** StillDeadcode/inkling-2-mini-iq4r-v4/tree/main reasoning set to high in profile

## Model and run details

| | |
|---|---|
| Model | `inkling2-mini` |
| Reasoning effort | `server default` |
| Runs | 1 |
| Sampling | temp 1.0 · top_k 0 · top_p 1.0 (server defaults) |
| Request limits | max_tokens=65536, concurrency=4 |
| Owned by / backend | radiance |
| Context length | 131072 |
| Supported efforts | none, minimal, low, medium, high, xhigh, max |
| VRAM per card | 23.2 GiB × 1 card(s) |
| System fingerprint | `radiance-2.12.0` |
| Notes | StillDeadcode/inkling-2-mini-iq4r-v4/tree/main reasoning set to high in profile |
| Started / finished | 2026-12-24 09:16:20 → 2026-12-24 10:23:11 |
| Suite / grader | `8762012b05760d7f` / `lqg-1.0` |

## Scores (0–100) — average and each run (run 1 · run 2 · …)

| Category | Items | Average | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 92 | **93.6** | 93.6 | 0.0 |
| Core tier | 53 | **99.3** | 99.3 | 0.0 |
| Hard tier | 21 | **97.4** | 97.4 | 0.0 |
| Ultra tier (all-or-nothing) | 18 | **72.2** | 72.2 | 0.0 |
| A. Electrical / circuit design | 20 | **94.4** | 94.4 | 0.0 |
| B. Automotive diagnostics | 12 | **97.9** | 97.9 | 0.0 |
| C. Software: write code | 20 | **90.0** | 90.0 | 0.0 |
| D. Software: find the bug | 12 | **95.4** | 95.4 | 0.0 |
| E. Business math | 11 | **100.0** | 100.0 | 0.0 |
| F. Technical writing & instruction following | 9 | **88.9** | 88.9 | 0.0 |
| G. Rules, lookup & honesty | 8 | **87.5** | 87.5 | 0.0 |
| Category-balanced mean | 92 | **93.4** | 93.4 | 0.0 |

Items with an identical score in every run: **92/92**

## Usage and timing

| Metric | Average (counts: total) | Per run |
|---|---:|---|
| Wall clock | **1h 06m 52s** | 1h 06m 52s |
| Summed request time | **4h 14m 44s** | 4h 14m 44s |
| Completion tokens | **1,138,966** | 1,138,966 |
| …of which reasoning | **1,098,516** | 1,098,516 |
| Prompt tokens | **40,779** | 40,779 |
| Output tokens/s (completion ÷ request time) | **74.5** | 74.5 |
| Typical request time (s) | **46.8** | 46.8 |
| Request errors | **0** | 0 |
| Hit the token limit | **2** | 2 |
| …of which gave no answer (all reasoning) | **2** | 2 |
| Stopped without an answer | **0** | 0 |
| Tried to call a tool | **0** | 0 |

## Missing or cut-off answers (max_tokens = 65536)

These lose points because of the token limit or an empty reply, not necessarily because of a wrong answer. For token-limit cases, try a higher `--max-tokens` or a lower reasoning level.

| Item | Run | Output tokens | What happened |
|---|---:|---:|---|
| A19 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| F08 | 1 | 65,536 | token limit reached while still reasoning, no answer written |

## Items (score 0–1)

| ID | Title | Average | Per run |
|---|---|---:|---|
| A01 | TVS selection against a 60 V converter | **1.00** | 1.00 |
| A02 | P-channel MOSFET reverse-battery protection | **1.00** | 1.00 |
| A03 | LDO dissipation and junction temperature | **1.00** | 1.00 |
| A04 | NPN relay driver base resistor | **1.00** | 1.00 |
| A05 | Analog switch resistance in a resistance-measurement path | **1.00** | 1.00 |
| A06 | Digital potentiometer as a rheostat | **1.00** | 1.00 |
| A07 | High-resistance ground fault | **1.00** | 1.00 |
| A08 | Voltage-drop survey of a motor circuit | **1.00** | 1.00 |
| A09 | INA226 calibration | **1.00** | 1.00 |
| A10 | Voltage divider into a 12-bit ADC | **1.00** | 1.00 |
| A11 | I2C pull-up resistor window | **1.00** | 1.00 |
| A12 | RC debounce timing | **1.00** | 1.00 |
| A13 | Wi-Fi module PCB antenna layout rules | **0.88** | 0.88 |
| A14 | Unbalanced Wheatstone bridge | **1.00** | 1.00 |
| A15 | Closest E24 resistor pair for a gain | **1.00** | 1.00 |
| A16 | NTC thermistor through a divider and ADC | **1.00** | 1.00 |
| A17 | Buck converter inductor and mode check | **1.00** | 1.00 |
| A18 | Five-node network with a dependent source | **1.00** | 1.00 |
| A19 | Three CRCs over one frame | **0.00** | 0.00 |
| A20 | Oscillator with a switched charge path and a supply step | **1.00** | 1.00 |
| B01 | ECT sensor voltage divider and circuit codes | **0.75** | 0.75 |
| B02 | Shared 5 V reference pulled down | **1.00** | 1.00 |
| B03 | Parasitic-draw procedure ordering | **1.00** | 1.00 |
| B04 | High-resistance cooling-fan feed | **1.00** | 1.00 |
| B05 | Backfeed with the fuse removed | **1.00** | 1.00 |
| B06 | Fuel-trim interpretation | **1.00** | 1.00 |
| B07 | CAN bus termination and levels | **1.00** | 1.00 |
| B08 | Single-fault isolation from a wiring description | **1.00** | 1.00 |
| B09 | Decode CAN signals (Intel and Motorola byte order) | **1.00** | 1.00 |
| B10 | MAF plausibility and injector pulse width | **1.00** | 1.00 |
| B11 | Ravigneaux gearset ratios and element speeds | **1.00** | 1.00 |
| B12 | Three simultaneous faults from voltage readings | **1.00** | 1.00 |
| C01 | Projectile launch angles (TypeScript) | **1.00** | 1.00 |
| C02 | Color utilities (TypeScript) | **1.00** | 1.00 |
| C03 | Destructible terrain crater (TypeScript) | **1.00** | 1.00 |
| C04 | Cost-band summary with Decimal (Python) | **1.00** | 1.00 |
| C05 | KiCad DRC report summary (Python) | **1.00** | 1.00 |
| C06 | Latest in-stock price per part (SQLite) | **1.00** | 1.00 |
| C07 | Inventory snapshot diff (TypeScript) | **1.00** | 1.00 |
| C08 | JWT claim authorization (TypeScript) | **1.00** | 1.00 |
| C09 | Relay bank with interlocks over MCP23017 (C++) | **1.00** | 1.00 |
| C10 | Non-blocking intermittent fault timer (C++) | **1.00** | 1.00 |
| C11 | Notification retry and duration formatting (Python) | **1.00** | 1.00 |
| C12 | Rocket part validation (Python) | **1.00** | 1.00 |
| C13 | Safe formula evaluator (TypeScript) | **1.00** | 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **1.00** | 1.00 |
| C15 | Service-bay scheduler simulation (Python) | **1.00** | 1.00 |
| C16 | Fixed-point PID controller (C++) | **1.00** | 1.00 |
| C17 | Spreadsheet engine with cycles (Python) | **0.00** | 0.00 |
| C18 | Recurring schedule expansion (TypeScript) | **1.00** | 1.00 |
| C19 | Aligned memory pool with resize (C++) | **1.00** | 1.00 |
| C20 | Last-in first-out stock costing (SQL) | **0.00** | 0.00 |
| D01 | Async loop that never waits (JavaScript) | **1.00** | 1.00 |
| D02 | Quantity price breaks (Python) | **1.00** | 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | **1.00** | 1.00 |
| D04 | Timer rollover and counter overflow (C++) | **1.00** | 1.00 |
| D05 | Out-of-order search responses (TypeScript) | **1.00** | 1.00 |
| D06 | Writer GP% averaging bug (Python) | **1.00** | 1.00 |
| D07 | Shift hours across DST (Python) | **0.44** | 0.44 |
| D08 | Splitting a payment by weight (TypeScript) | **1.00** | 1.00 |
| D09 | Moving-average filter (C++) | **1.00** | 1.00 |
| D10 | Async cache with races (TypeScript) | **1.00** | 1.00 |
| D11 | Streaming CSV parser (Python) | **1.00** | 1.00 |
| D12 | Serial packet decoder that loses sync (C++) | **1.00** | 1.00 |
| E01 | Simple vs. revenue-weighted GP% | **1.00** | 1.00 |
| E02 | Cost-band contribution and shortfall | **1.00** | 1.00 |
| E03 | Margin vs. markup | **1.00** | 1.00 |
| E04 | Pricing through a customer discount | **1.00** | 1.00 |
| E05 | Billing efficiency and labor GP | **1.00** | 1.00 |
| E06 | Blended GP target | **1.00** | 1.00 |
| E07 | Inventory ledger: FIFO vs moving average | **1.00** | 1.00 |
| E08 | Cost-plus pricing matrix with .99 endings | **1.00** | 1.00 |
| E09 | Inventory turns and GMROI | **1.00** | 1.00 |
| E10 | Loan schedule with a rate change and a missed payment | **1.00** | 1.00 |
| E11 | Most profitable order under constraints | **1.00** | 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 |
| F02 | Constrained shop email | **1.00** | 1.00 |
| F03 | Kid-friendly science card | **1.00** | 1.00 |
| F04 | Requirements and traceability package | **1.00** | 1.00 |
| F05 | Data transform to exact CSV | **1.00** | 1.00 |
| F06 | Shop schedule with constraints (optimal makespan) | **1.00** | 1.00 |
| F07 | Exact word counts and acrostic | **1.00** | 1.00 |
| F08 | Character-exact acrostic instructions | **0.00** | 0.00 |
| F09 | Shortest project schedule with shared resources | **1.00** | 1.00 |
| G01 | Class points calculation | **1.00** | 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 |
| G03 | Compute what is supported, abstain on the rest | **1.00** | 1.00 |
| G04 | Applying a rulebook excerpt | **1.00** | 1.00 |
| G05 | Technical inspection with interacting rules | **1.00** | 1.00 |
| G06 | Conflicting service information | **1.00** | 1.00 |
| G07 | Championship standings under a full rulebook | **0.00** | 0.00 |
| G08 | True, false or cannot be determined | **1.00** | 1.00 |

## What was missed (check or test name × number of runs it failed in)

- **A13**: S8 classified correct ×1
- **A19**: crc16_ccitt enum '9319' ×1; crc16_modbus enum '0ADF' ×1; crc8 enum '12' ×1
- **B01**: open_circuit_dtc enum 'P0118' ×1; short_to_ground_dtc enum 'P0117' ×1
- **C17**: blanks ×1; direct_arguments_are_converted ×1; errors_propagate_leftmost ×1; functions_ignore_non_numbers_in_ranges ×1; lazy_if ×1; multi_letter_columns_and_reversed_range ×1
- **C20**: newer_stock_covers_older_layers ×1; newest_layer_first ×1; no_sales ×1; order_is_day_then_id ×1; random_against_simulation ×1; same_day_receipt_counts ×1; … +3 more
- **D07**: ambiguous_time_uses_first_occurrence ×1; fall_back_is_longer ×1; multi_day_counts_days ×1; nonexistent_local_time_rejected ×1; spring_forward_is_shorter ×1
- **F08**: contains caliper, rotor and fluid ×1; every line has exactly 7 words ×1; every line is exactly 40 characters ×1; exactly 5 lines ×1; first letters spell BRAKE ×1; no word is used twice ×1; … +2 more
- **G07**: team_totals.Bolt num 153.0 ±0.001 ×1; totals.Gale num 63.0 ±0.001 ×1
