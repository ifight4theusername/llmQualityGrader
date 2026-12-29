# LLM Quality Grader report — qwen4-35b-a3b · effort `default` · 3 run(s)

![Result card](card.svg)

> **Notes:** qwen4-IQ3_XXS via qwen4_fast serve.py, RTX 5060 Ti 16GB + RAM expert mirror, MTP dflash2

## Model and run details

| | |
|---|---|
| Model | `qwen4-35b-a3b` |
| Reasoning effort | `server default` |
| Runs | 3 |
| Sampling | server sampling defaults (not recorded) |
| Request limits | max_tokens=65536, concurrency=2 |
| Owned by / backend | qwen4_fast |
| Context length | 180224 |
| Notes | qwen4-IQ3_XXS via qwen4_fast serve.py, RTX 5060 Ti 16GB + RAM expert mirror, MTP dflash2 |
| Started / finished | 2026-12-30 01:01:04 → 2026-12-30 04:27:12 |
| Suite / grader | `6a83a70729f227b3` / `lqg-1.0` |

## Scores (0–100) — average and each run (run 1 · run 2 · …)

| Category | Items | Average | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 92 | **88.3** | 88.4 · 89.2 · 87.4 | 1.8 |
| Core tier | 53 | **97.4** | 97.7 · 98.1 · 96.2 | 1.9 |
| Hard tier | 21 | **96.7** | 97.6 · 95.4 · 97.2 | 2.2 |
| Ultra tier (all-or-nothing) | 18 | **51.9** | 50.0 · 55.6 · 50.0 | 5.6 |
| A. Electrical / circuit design | 20 | **89.8** | 89.4 · 90.0 · 90.0 | 0.6 |
| B. Automotive diagnostics | 12 | **97.2** | 100.0 · 95.8 · 95.8 | 4.2 |
| C. Software: write code | 20 | **76.2** | 79.2 · 80.0 · 69.5 | 10.5 |
| D. Software: find the bug | 12 | **88.9** | 83.3 · 91.7 · 91.7 | 8.3 |
| E. Business math | 11 | **98.0** | 97.0 · 97.2 · 100.0 | 3.0 |
| F. Technical writing & instruction following | 9 | **88.0** | 88.0 · 87.2 · 88.9 | 1.7 |
| G. Rules, lookup & honesty | 8 | **87.5** | 87.5 · 87.5 · 87.5 | 0.0 |
| Category-balanced mean | 92 | **89.4** | 89.2 · 89.9 · 89.1 | 0.8 |

Items with an identical score in every run: **82/92**

## Usage and timing

| Metric | Average (counts: total) | Per run |
|---|---:|---|
| Wall clock | **1h 08m 42s** | 1h 07m 35s · 1h 10m 33s · 1h 07m 59s |
| Summed request time | **2h 14m 46s** | 2h 13m 51s · 2h 17m 36s · 2h 12m 50s |
| Completion tokens | **807,480** | 792,307 · 819,557 · 810,575 |
| …of which reasoning | **—** | — · — · — |
| Prompt tokens | **38,563** | 38,563 · 38,563 · 38,563 |
| Output tokens/s (completion ÷ request time) | **99.9** | 98.7 · 99.3 · 101.7 |
| Typical request time (s) | **21.8** | 25.2 · 18.0 · 22.2 |
| Request errors | **0** | 0 · 0 · 0 |
| Hit the token limit | **3** | 1 · 1 · 1 |
| …of which gave no answer (all reasoning) | **0** | 0 · 0 · 0 |
| Stopped without an answer | **0** | 0 · 0 · 0 |
| Tried to call a tool | **0** | 0 · 0 · 0 |

## Missing or cut-off answers (max_tokens = 65536)

These lose points because of the token limit or an empty reply, not necessarily because of a wrong answer. For token-limit cases, try a higher `--max-tokens` or a lower reasoning level.

| Item | Run | Output tokens | What happened |
|---|---:|---:|---|
| C20 | 1 | 65,536 | token limit reached partway through the answer |
| C20 | 2 | 65,536 | token limit reached partway through the answer |
| C20 | 3 | 65,536 | token limit reached partway through the answer |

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
| A10 | Voltage divider into a 12-bit ADC | **1.00** | 1.00 · 1.00 · 1.00 |
| A11 | I2C pull-up resistor window | **1.00** | 1.00 · 1.00 · 1.00 |
| A12 | RC debounce timing | **1.00** | 1.00 · 1.00 · 1.00 |
| A13 | Wi-Fi module PCB antenna layout rules | **0.96** | 0.88 · 1.00 · 1.00 |
| A14 | Unbalanced Wheatstone bridge | **1.00** | 1.00 · 1.00 · 1.00 |
| A15 | Closest E24 resistor pair for a gain | **1.00** | 1.00 · 1.00 · 1.00 |
| A16 | NTC thermistor through a divider and ADC | **1.00** | 1.00 · 1.00 · 1.00 |
| A17 | Buck converter inductor and mode check | **1.00** | 1.00 · 1.00 · 1.00 |
| A18 | Five-node network with a dependent source | **0.00** | 0.00 · 0.00 · 0.00 |
| A19 | Three CRCs over one frame | **0.00** | 0.00 · 0.00 · 0.00 |
| A20 | Oscillator with a switched charge path and a supply step | **1.00** | 1.00 · 1.00 · 1.00 |
| B01 | ECT sensor voltage divider and circuit codes | **1.00** | 1.00 · 1.00 · 1.00 |
| B02 | Shared 5 V reference pulled down | **1.00** | 1.00 · 1.00 · 1.00 |
| B03 | Parasitic-draw procedure ordering | **1.00** | 1.00 · 1.00 · 1.00 |
| B04 | High-resistance cooling-fan feed | **1.00** | 1.00 · 1.00 · 1.00 |
| B05 | Backfeed with the fuse removed | **1.00** | 1.00 · 1.00 · 1.00 |
| B06 | Fuel-trim interpretation | **1.00** | 1.00 · 1.00 · 1.00 |
| B07 | CAN bus termination and levels | **1.00** | 1.00 · 1.00 · 1.00 |
| B08 | Single-fault isolation from a wiring description | **1.00** | 1.00 · 1.00 · 1.00 |
| B09 | Decode CAN signals (Intel and Motorola byte order) | **1.00** | 1.00 · 1.00 · 1.00 |
| B10 | MAF plausibility and injector pulse width | **0.67** | 1.00 · 0.50 · 0.50 |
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
| C09 | Relay bank with interlocks over MCP23017 (C++) | **0.00** | 0.00 · 0.00 · 0.00 |
| C10 | Non-blocking intermittent fault timer (C++) | **0.67** | 1.00 · 1.00 · 0.00 |
| C11 | Notification retry and duration formatting (Python) | **0.98** | 0.93 · 1.00 · 1.00 |
| C12 | Rocket part validation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C13 | Safe formula evaluator (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **0.94** | 0.91 · 1.00 · 0.91 |
| C15 | Service-bay scheduler simulation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C16 | Fixed-point PID controller (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C17 | Spreadsheet engine with cycles (Python) | **0.00** | 0.00 · 0.00 · 0.00 |
| C18 | Recurring schedule expansion (TypeScript) | **0.00** | 0.00 · 0.00 · 0.00 |
| C19 | Aligned memory pool with resize (C++) | **0.67** | 1.00 · 1.00 · 0.00 |
| C20 | Last-in first-out stock costing (SQL) | **0.00** | 0.00 · 0.00 · 0.00 |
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
| D11 | Streaming CSV parser (Python) | **0.67** | 0.00 · 1.00 · 1.00 |
| D12 | Serial packet decoder that loses sync (C++) | **0.00** | 0.00 · 0.00 · 0.00 |
| E01 | Simple vs. revenue-weighted GP% | **1.00** | 1.00 · 1.00 · 1.00 |
| E02 | Cost-band contribution and shortfall | **1.00** | 1.00 · 1.00 · 1.00 |
| E03 | Margin vs. markup | **1.00** | 1.00 · 1.00 · 1.00 |
| E04 | Pricing through a customer discount | **1.00** | 1.00 · 1.00 · 1.00 |
| E05 | Billing efficiency and labor GP | **1.00** | 1.00 · 1.00 · 1.00 |
| E06 | Blended GP target | **1.00** | 1.00 · 1.00 · 1.00 |
| E07 | Inventory ledger: FIFO vs moving average | **0.89** | 0.67 · 1.00 · 1.00 |
| E08 | Cost-plus pricing matrix with .99 endings | **0.90** | 1.00 · 0.69 · 1.00 |
| E09 | Inventory turns and GMROI | **1.00** | 1.00 · 1.00 · 1.00 |
| E10 | Loan schedule with a rate change and a missed payment | **1.00** | 1.00 · 1.00 · 1.00 |
| E11 | Most profitable order under constraints | **1.00** | 1.00 · 1.00 · 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 · 1.00 · 1.00 |
| F02 | Constrained shop email | **1.00** | 1.00 · 1.00 · 1.00 |
| F03 | Kid-friendly science card | **1.00** | 1.00 · 1.00 · 1.00 |
| F04 | Requirements and traceability package | **1.00** | 1.00 · 1.00 · 1.00 |
| F05 | Data transform to exact CSV | **1.00** | 1.00 · 1.00 · 1.00 |
| F06 | Shop schedule with constraints (optimal makespan) | **1.00** | 1.00 · 1.00 · 1.00 |
| F07 | Exact word counts and acrostic | **0.92** | 0.92 · 0.85 · 1.00 |
| F08 | Character-exact acrostic instructions | **0.00** | 0.00 · 0.00 · 0.00 |
| F09 | Shortest project schedule with shared resources | **1.00** | 1.00 · 1.00 · 1.00 |
| G01 | Class points calculation | **1.00** | 1.00 · 1.00 · 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 · 1.00 · 1.00 |
| G03 | Compute what is supported, abstain on the rest | **1.00** | 1.00 · 1.00 · 1.00 |
| G04 | Applying a rulebook excerpt | **1.00** | 1.00 · 1.00 · 1.00 |
| G05 | Technical inspection with interacting rules | **1.00** | 1.00 · 1.00 · 1.00 |
| G06 | Conflicting service information | **1.00** | 1.00 · 1.00 · 1.00 |
| G07 | Championship standings under a full rulebook | **0.00** | 0.00 · 0.00 · 0.00 |
| G08 | True, false or cannot be determined | **1.00** | 1.00 · 1.00 · 1.00 |

## What was missed (check or test name × number of runs it failed in)

- **A13**: S8 classified correct ×1
- **A18**: supply_power_mw num 268.08921427142116 ±0.002 or ±0.4% ×3; dependent_source_ma num 1.2237449606948285 ±0.002 or ±0.4% ×2; v1 num 12.829616072024118 ±0.002 or ±0.4% ×2; v2 num 7.030435326607608 ±0.002 or ±0.4% ×2; v3 num 5.850169152956118 ±0.002 or ±0.4% ×2; v4 num 4.582945405217951 ±0.002 or ±0.4% ×2; … +1 more
- **A19**: crc16_modbus enum '0ADF' ×3; crc16_ccitt enum '9319' ×2
- **B10**: fuel_flow_gps num 0.9659863945578231 ±0.001 or ±0.1% ×2; fuel_per_cylinder_event_mg num 11.591836734693878 ±0.05 or ±0.1% ×2; injector_duty_pct num 7.832322118036404 ±0.05 or ±0.1% ×2; injector_pulse_width_ms num 3.7595146166574738 ±0.005 or ±0.1% ×2
- **C09**: [compile] ×3
- **C10**: [compile] ×1
- **C11**: fmt_hours ×1
- **C14**: multi_frame ×1; unknown_pid_stops_payload ×1
- **C17**: direct_arguments_are_converted ×2; functions_ignore_non_numbers_in_ranges ×2; multi_letter_columns_and_reversed_range ×2; cycle_through_untaken_branch_and_range ×1; errors_propagate_leftmost ×1; long_dependency_chain ×1; … +2 more
- **C18**: count is anchored at start, not the window ×1; daily interval and count ×1; exclusions still use up count ×1; minus fifth weekday ×1; ordinal weekdays ×1; until is inclusive ×1; … +1 more
- **C19**: alignment_gap_stays_usable ×1; many_gaps_stay_fast ×1; random_against_model ×1; resize_keeps_alignment ×1; resize_prefers_staying_put ×1
- **C20**: [extract] ×3
- **D11**: blank_lines_versus_empty_fields ×1; byte_order_mark_only_at_the_start ×1; crlf_and_lone_cr ×1; escaped_quotes ×1; feeders_are_independent ×1; last_row_without_newline ×1; … +5 more
- **D12**: bad_lengths ×2; corrupt_frame_then_good ×2; good_frame_hidden_inside_false_start ×2; random_streams ×2; several_frames_released_at_once ×2; [crash] ×1; … +3 more
- **E07**: avg_cogs num 2039.6009615384617 ±0.01 ×1; cogs_difference num 10.399038461538339 ±0.01 ×1
- **E08**: gp_pct num 37.37 ±0.01 ×1; lines[line=L5].unit_retail num 40.99 ±0.001 ×1; total_retail num 1826.83 ±0.01 ×1
- **F07**: first letters spell FUSES ×1; sentence 1 has exactly 7 words ×1
- **F08**: the letter s never appears ×3; every line is exactly 40 characters ×2; contains caliper, rotor and fluid ×1; every line has exactly 7 words ×1
- **G07**: final_order list ['Cruz', 'Boyd', 'Egan', 'Diaz', 'Ibsen', 'Jung', 'Frey', 'Hart', 'Gale', 'Ames'] ×3; team_totals.Bolt num 153.0 ±0.001 ×3; team_totals.Dart num 142.5 ±0.001 ×3; totals.Hart num 64.0 ±0.001 ×3; team_totals.Apex num 132.0 ±0.001 ×2; team_totals.Crest num 168.0 ±0.001 ×2; … +6 more
