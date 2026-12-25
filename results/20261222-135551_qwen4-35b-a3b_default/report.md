# LLM Quality Grader report — qwen4-35b-a3b · effort `default` · 3 run(s)

![Result card](card.png)

> **Notes:** StillDeadCode qwen4-35b-a3b-iq5r-v4-df2-1215.rad

## Model and run details

| | |
|---|---|
| Model | `qwen4-35b-a3b` |
| Reasoning effort | `server default` |
| Runs | 3 |
| Sampling | temp 1.0 · top_k 20 · top_p 0.95 (server defaults) |
| Request limits | max_tokens=65536, concurrency=4 |
| Owned by / backend | radiance |
| Context length | 200000 |
| Supported efforts | none, minimal, low, high, xhigh |
| VRAM per card | 28.5 GiB × 1 card(s) |
| System fingerprint | `radiance-2.11.0` |
| Notes | StillDeadCode qwen4-35b-a3b-iq5r-v4-df2-1215.rad |
| Started / finished | 2026-12-22 13:55:51 → 2026-12-22 15:11:36 |
| Suite / grader | `8762012b05760d7f` / `lqg-1.0` |

## Scores (0–100) — average and each run (run 1 · run 2 · …)

| Category | Items | Average | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 92 | **91.0** | 92.2 · 90.4 · 90.4 | 1.7 |
| Core tier | 53 | **98.9** | 98.7 · 99.7 · 98.1 | 1.6 |
| Hard tier | 21 | **95.2** | 92.7 · 96.9 · 96.2 | 4.2 |
| Ultra tier (all-or-nothing) | 18 | **63.0** | 72.2 · 55.6 · 61.1 | 16.7 |
| A. Electrical / circuit design | 20 | **93.3** | 95.0 · 90.0 · 95.0 | 5.0 |
| B. Automotive diagnostics | 12 | **96.2** | 90.6 · 97.9 · 100.0 | 9.4 |
| C. Software: write code | 20 | **85.6** | 81.8 · 90.0 · 85.0 | 8.2 |
| D. Software: find the bug | 12 | **92.0** | 96.3 · 91.7 · 88.0 | 8.3 |
| E. Business math | 11 | **96.0** | 100.0 · 87.9 · 100.0 | 12.1 |
| F. Technical writing & instruction following | 9 | **87.0** | 100.0 · 87.3 · 73.7 | 26.3 |
| G. Rules, lookup & honesty | 8 | **87.2** | 87.5 · 86.5 · 87.5 | 1.0 |
| Category-balanced mean | 92 | **91.0** | 93.0 · 90.2 · 89.9 | 3.1 |

Items with an identical score in every run: **72/92**

## Usage and timing

| Metric | Average (counts: total) | Per run |
|---|---:|---|
| Wall clock | **25m 15s** | 24m 14s · 27m 01s · 24m 30s |
| Summed request time | **1h 36m 56s** | 1h 33m 54s · 1h 42m 24s · 1h 34m 30s |
| Completion tokens | **833,166** | 799,804 · 886,553 · 813,142 |
| …of which reasoning | **786,412** | 753,086 · 838,904 · 767,246 |
| Prompt tokens | **38,563** | 38,563 · 38,563 · 38,563 |
| Output tokens/s (completion ÷ request time) | **143.2** | 142.0 · 144.3 · 143.4 |
| Typical request time (s) | **11.1** | 11.5 · 10.4 · 11.4 |
| Request errors | **0** | 0 · 0 · 0 |
| Hit the token limit | **3** | 1 · 2 · 0 |
| …of which gave no answer (all reasoning) | **3** | 1 · 2 · 0 |
| Stopped without an answer | **0** | 0 · 0 · 0 |
| Tried to call a tool | **0** | 0 · 0 · 0 |

## Missing or cut-off answers (max_tokens = 65536)

These lose points because of the token limit or an empty reply, not necessarily because of a wrong answer. For token-limit cases, try a higher `--max-tokens` or a lower reasoning level.

| Item | Run | Output tokens | What happened |
|---|---:|---:|---|
| A19 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| C20 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| E11 | 2 | 65,536 | token limit reached while still reasoning, no answer written |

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
| A13 | Wi-Fi module PCB antenna layout rules | **1.00** | 1.00 · 1.00 · 1.00 |
| A14 | Unbalanced Wheatstone bridge | **1.00** | 1.00 · 1.00 · 1.00 |
| A15 | Closest E24 resistor pair for a gain | **1.00** | 1.00 · 1.00 · 1.00 |
| A16 | NTC thermistor through a divider and ADC | **1.00** | 1.00 · 1.00 · 1.00 |
| A17 | Buck converter inductor and mode check | **1.00** | 1.00 · 1.00 · 1.00 |
| A18 | Five-node network with a dependent source | **1.00** | 1.00 · 1.00 · 1.00 |
| A19 | Three CRCs over one frame | **0.00** | 0.00 · 0.00 · 0.00 |
| A20 | Oscillator with a switched charge path and a supply step | **0.67** | 1.00 · 0.00 · 1.00 |
| B01 | ECT sensor voltage divider and circuit codes | **0.96** | 0.88 · 1.00 · 1.00 |
| B02 | Shared 5 V reference pulled down | **1.00** | 1.00 · 1.00 · 1.00 |
| B03 | Parasitic-draw procedure ordering | **1.00** | 1.00 · 1.00 · 1.00 |
| B04 | High-resistance cooling-fan feed | **1.00** | 1.00 · 1.00 · 1.00 |
| B05 | Backfeed with the fuse removed | **1.00** | 1.00 · 1.00 · 1.00 |
| B06 | Fuel-trim interpretation | **1.00** | 1.00 · 1.00 · 1.00 |
| B07 | CAN bus termination and levels | **1.00** | 1.00 · 1.00 · 1.00 |
| B08 | Single-fault isolation from a wiring description | **1.00** | 1.00 · 1.00 · 1.00 |
| B09 | Decode CAN signals (Intel and Motorola byte order) | **0.92** | 1.00 · 0.75 · 1.00 |
| B10 | MAF plausibility and injector pulse width | **1.00** | 1.00 · 1.00 · 1.00 |
| B11 | Ravigneaux gearset ratios and element speeds | **0.67** | 0.00 · 1.00 · 1.00 |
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
| C10 | Non-blocking intermittent fault timer (C++) | **0.82** | 0.45 · 1.00 · 1.00 |
| C11 | Notification retry and duration formatting (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C12 | Rocket part validation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C13 | Safe formula evaluator (TypeScript) | **0.67** | 0.00 · 1.00 · 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **0.97** | 0.91 · 1.00 · 1.00 |
| C15 | Service-bay scheduler simulation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C16 | Fixed-point PID controller (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C17 | Spreadsheet engine with cycles (Python) | **0.00** | 0.00 · 0.00 · 0.00 |
| C18 | Recurring schedule expansion (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C19 | Aligned memory pool with resize (C++) | **0.33** | 0.00 · 1.00 · 0.00 |
| C20 | Last-in first-out stock costing (SQL) | **0.33** | 1.00 · 0.00 · 0.00 |
| D01 | Async loop that never waits (JavaScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D02 | Quantity price breaks (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D04 | Timer rollover and counter overflow (C++) | **0.67** | 1.00 · 1.00 · 0.00 |
| D05 | Out-of-order search responses (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D06 | Writer GP% averaging bug (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D07 | Shift hours across DST (Python) | **0.70** | 0.56 · 1.00 · 0.56 |
| D08 | Splitting a payment by weight (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D09 | Moving-average filter (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D10 | Async cache with races (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D11 | Streaming CSV parser (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D12 | Serial packet decoder that loses sync (C++) | **0.67** | 1.00 · 0.00 · 1.00 |
| E01 | Simple vs. revenue-weighted GP% | **1.00** | 1.00 · 1.00 · 1.00 |
| E02 | Cost-band contribution and shortfall | **1.00** | 1.00 · 1.00 · 1.00 |
| E03 | Margin vs. markup | **1.00** | 1.00 · 1.00 · 1.00 |
| E04 | Pricing through a customer discount | **1.00** | 1.00 · 1.00 · 1.00 |
| E05 | Billing efficiency and labor GP | **1.00** | 1.00 · 1.00 · 1.00 |
| E06 | Blended GP target | **1.00** | 1.00 · 1.00 · 1.00 |
| E07 | Inventory ledger: FIFO vs moving average | **0.89** | 1.00 · 0.67 · 1.00 |
| E08 | Cost-plus pricing matrix with .99 endings | **1.00** | 1.00 · 1.00 · 1.00 |
| E09 | Inventory turns and GMROI | **1.00** | 1.00 · 1.00 · 1.00 |
| E10 | Loan schedule with a rate change and a missed payment | **1.00** | 1.00 · 1.00 · 1.00 |
| E11 | Most profitable order under constraints | **0.67** | 1.00 · 0.00 · 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 · 1.00 · 1.00 |
| F02 | Constrained shop email | **0.98** | 1.00 · 0.93 · 1.00 |
| F03 | Kid-friendly science card | **1.00** | 1.00 · 1.00 · 1.00 |
| F04 | Requirements and traceability package | **1.00** | 1.00 · 1.00 · 1.00 |
| F05 | Data transform to exact CSV | **1.00** | 1.00 · 1.00 · 1.00 |
| F06 | Shop schedule with constraints (optimal makespan) | **0.88** | 1.00 · 1.00 · 0.64 |
| F07 | Exact word counts and acrostic | **0.97** | 1.00 · 0.92 · 1.00 |
| F08 | Character-exact acrostic instructions | **0.33** | 1.00 · 0.00 · 0.00 |
| F09 | Shortest project schedule with shared resources | **0.67** | 1.00 · 1.00 · 0.00 |
| G01 | Class points calculation | **1.00** | 1.00 · 1.00 · 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 · 1.00 · 1.00 |
| G03 | Compute what is supported, abstain on the rest | **1.00** | 1.00 · 1.00 · 1.00 |
| G04 | Applying a rulebook excerpt | **0.97** | 1.00 · 0.92 · 1.00 |
| G05 | Technical inspection with interacting rules | **1.00** | 1.00 · 1.00 · 1.00 |
| G06 | Conflicting service information | **1.00** | 1.00 · 1.00 · 1.00 |
| G07 | Championship standings under a full rulebook | **0.00** | 0.00 · 0.00 · 0.00 |
| G08 | True, false or cannot be determined | **1.00** | 1.00 · 1.00 · 1.00 |

## What was missed (check or test name × number of runs it failed in)

- **A19**: crc16_ccitt enum '9319' ×3; crc16_modbus enum '0ADF' ×2; crc8 enum '12' ×1
- **A20**: charge1_end_ms num 12.01596218165745 ±0.005 or ±0.4% ×1; charge3_end_ms num 49.30818494034906 ±0.005 or ±0.4% ×1; charge6_end_ms num 139.37939201991156 ±0.005 or ±0.4% ×1; v_at_120ms num 4.125396928757191 ±0.005 or ±0.4% ×1; v_at_60ms num 2.64336743522176 ±0.005 or ±0.4% ×1
- **B01**: scan_shows_minus_40c_means enum 'OPEN_CIRCUIT' ×1
- **B09**: torque_nm num -810.5 ±0.01 or ±0.1% ×1
- **B11**: input_rpm_4th num 1914.2156862745096 ±0.002 or ±0.4% ×1; s1_rpm_4th num 4306.985294117647 ±0.002 or ±0.4% ×1
- **C10**: no_drift_schedule_from_previous_deadline ×1; rand_out_of_range_clamped ×1; restart_after_stop ×1; start_turns_on_and_draws_interval ×1; start_while_active_ignored ×1; toggles_at_exact_interval ×1
- **C13**: RangeError division by zero / non-finite ×1; ReferenceError unknown names ×1; SyntaxError on malformed ×1; TypeError wrong arity ×1; decimals and variables ×1; functions ×1; … +6 more
- **C14**: unknown_pid_stops_payload ×1
- **C17**: blanks ×2; comparisons ×2; concat_formatting ×2; cycle_through_untaken_branch_and_range ×1; iferror_cannot_rescue_a_member_but_can_rescue_a_dependent ×1; overlapping_cycles ×1; … +3 more
- **C19**: [compile] ×1; random_against_model ×1
- **C20**: [extract] ×1; newer_stock_covers_older_layers ×1; newest_layer_first ×1; order_is_day_then_id ×1; random_against_simulation ×1; shortfall_is_lost_not_backordered ×1; … +1 more
- **D04**: [compile] ×1
- **D07**: ambiguous_time_uses_first_occurrence ×2; fall_back_is_longer ×2; multi_day_counts_days ×2; spring_forward_is_shorter ×2
- **D12**: bad_lengths ×1; clean_frames ×1; corrupt_frame_then_good ×1; good_frame_hidden_inside_false_start ×1; longest_payload ×1; noise_between_frames ×1; … +3 more
- **E07**: avg_cogs num 2039.6009615384617 ±0.01 ×1; cogs_difference num 10.399038461538339 ±0.01 ×1
- **E11**: goods_cost num 1326.4 ±0.004 ×1; profit num 905.4 ±0.004 ×1; units.P1 int 0 ×1; units.P2 int 10 ×1; units.P3 int 120 ×1; units.P4 int 0 ×1; … +1 more
- **F02**: fact: 52–55% on parts under $50 ×1
- **F06**: fully valid schedule with makespan <= 6 (optimal) ×1; no 'tech overlap' violation ×1
- **F07**: sentence 2 has exactly 8 words ×1
- **F08**: the letter s never appears ×2; every line is exactly 40 characters ×1; only letters, single spaces and a final period ×1
- **F09**: schedule is valid and has the minimum finish time ×1
- **G04**: penalty_laps.88 num 10 ±0.001 ×1
- **G07**: final_order list ['Cruz', 'Boyd', 'Egan', 'Diaz', 'Ibsen', 'Jung', 'Frey', 'Hart', 'Gale', 'Ames'] ×3; team_totals.Dart num 142.5 ±0.001 ×3; totals.Diaz num 76.0 ±0.001 ×3; totals.Ames num 60.0 ±0.001 ×2; totals.Hart num 64.0 ±0.001 ×2; team_totals.Apex num 132.0 ±0.001 ×1; … +3 more
