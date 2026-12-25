# LLM Quality Grader report — qwen4-35b-a3b · effort `default` · 3 run(s)

![Result card](card.png)

> **Notes:** StillDeadcode qwen4-35b-a3b-iq6r-v4-df2-1215.rad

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
| VRAM per card | 28.9 GiB × 1 card(s) |
| System fingerprint | `radiance-2.11.0` |
| Notes | StillDeadcode qwen4-35b-a3b-iq6r-v4-df2-1215.rad |
| Started / finished | 2026-12-22 15:23:55 → 2026-12-22 17:09:24 |
| Suite / grader | `8762012b05760d7f` / `lqg-1.0` |

## Scores (0–100) — average and each run (run 1 · run 2 · …)

| Category | Items | Average | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 92 | **90.0** | 88.4 · 92.6 · 89.1 | 4.1 |
| Core tier | 53 | **100.0** | 100.0 · 100.0 · 100.0 | 0.0 |
| Hard tier | 21 | **96.0** | 92.1 · 96.0 · 100.0 | 7.9 |
| Ultra tier (all-or-nothing) | 18 | **53.7** | 50.0 · 66.7 · 44.4 | 22.2 |
| A. Electrical / circuit design | 20 | **88.3** | 85.0 · 90.0 · 90.0 | 5.0 |
| B. Automotive diagnostics | 12 | **96.9** | 99.0 · 100.0 · 91.7 | 8.3 |
| C. Software: write code | 20 | **86.4** | 79.5 · 89.5 · 90.0 | 10.5 |
| D. Software: find the bug | 12 | **86.4** | 88.0 · 88.0 · 83.3 | 4.6 |
| E. Business math | 11 | **99.1** | 100.0 · 97.2 · 100.0 | 2.8 |
| F. Technical writing & instruction following | 9 | **92.6** | 88.9 · 100.0 · 88.9 | 11.1 |
| G. Rules, lookup & honesty | 8 | **83.3** | 87.5 · 87.5 · 75.0 | 12.5 |
| Category-balanced mean | 92 | **90.4** | 89.7 · 93.2 · 88.4 | 4.8 |

Items with an identical score in every run: **78/92**

## Usage and timing

| Metric | Average (counts: total) | Per run |
|---|---:|---|
| Wall clock | **35m 10s** | 37m 33s · 31m 10s · 36m 46s |
| Summed request time | **2h 13m 52s** | 2h 22m 44s · 1h 57m 47s · 2h 21m 04s |
| Completion tokens | **786,859** | 839,863 · 708,736 · 811,978 |
| …of which reasoning | **740,620** | 794,588 · 661,437 · 765,835 |
| Prompt tokens | **38,563** | 38,563 · 38,563 · 38,563 |
| Output tokens/s (completion ÷ request time) | **98.1** | 98.1 · 100.3 · 95.9 |
| Typical request time (s) | **36.4** | 32.6 · 38.0 · 38.5 |
| Request errors | **0** | 0 · 0 · 0 |
| Hit the token limit | **6** | 2 · 1 · 3 |
| …of which gave no answer (all reasoning) | **6** | 2 · 1 · 3 |
| Stopped without an answer | **0** | 0 · 0 · 0 |
| Tried to call a tool | **0** | 0 · 0 · 0 |

## Missing or cut-off answers (max_tokens = 65536)

These lose points because of the token limit or an empty reply, not necessarily because of a wrong answer. For token-limit cases, try a higher `--max-tokens` or a lower reasoning level.

| Item | Run | Output tokens | What happened |
|---|---:|---:|---|
| A18 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| A18 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| A18 | 3 | 65,536 | token limit reached while still reasoning, no answer written |
| A19 | 3 | 65,536 | token limit reached while still reasoning, no answer written |
| A20 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| C20 | 3 | 65,536 | token limit reached while still reasoning, no answer written |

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
| A18 | Five-node network with a dependent source | **0.00** | 0.00 · 0.00 · 0.00 |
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
| B09 | Decode CAN signals (Intel and Motorola byte order) | **0.96** | 0.88 · 1.00 · 1.00 |
| B10 | MAF plausibility and injector pulse width | **1.00** | 1.00 · 1.00 · 1.00 |
| B11 | Ravigneaux gearset ratios and element speeds | **1.00** | 1.00 · 1.00 · 1.00 |
| B12 | Three simultaneous faults from voltage readings | **0.67** | 1.00 · 1.00 · 0.00 |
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
| C14 | OBD-II ISO-TP response decoder (Python) | **0.94** | 0.91 · 0.91 · 1.00 |
| C15 | Service-bay scheduler simulation (Python) | **0.67** | 0.00 · 1.00 · 1.00 |
| C16 | Fixed-point PID controller (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C17 | Spreadsheet engine with cycles (Python) | **0.33** | 0.00 · 0.00 · 1.00 |
| C18 | Recurring schedule expansion (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C19 | Aligned memory pool with resize (C++) | **0.33** | 0.00 · 1.00 · 0.00 |
| C20 | Last-in first-out stock costing (SQL) | **0.00** | 0.00 · 0.00 · 0.00 |
| D01 | Async loop that never waits (JavaScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D02 | Quantity price breaks (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D04 | Timer rollover and counter overflow (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D05 | Out-of-order search responses (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D06 | Writer GP% averaging bug (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D07 | Shift hours across DST (Python) | **0.70** | 0.56 · 0.56 · 1.00 |
| D08 | Splitting a payment by weight (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D09 | Moving-average filter (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D10 | Async cache with races (TypeScript) | **0.67** | 1.00 · 1.00 · 0.00 |
| D11 | Streaming CSV parser (Python) | **0.67** | 1.00 · 0.00 · 1.00 |
| D12 | Serial packet decoder that loses sync (C++) | **0.33** | 0.00 · 1.00 · 0.00 |
| E01 | Simple vs. revenue-weighted GP% | **1.00** | 1.00 · 1.00 · 1.00 |
| E02 | Cost-band contribution and shortfall | **1.00** | 1.00 · 1.00 · 1.00 |
| E03 | Margin vs. markup | **1.00** | 1.00 · 1.00 · 1.00 |
| E04 | Pricing through a customer discount | **1.00** | 1.00 · 1.00 · 1.00 |
| E05 | Billing efficiency and labor GP | **1.00** | 1.00 · 1.00 · 1.00 |
| E06 | Blended GP target | **1.00** | 1.00 · 1.00 · 1.00 |
| E07 | Inventory ledger: FIFO vs moving average | **1.00** | 1.00 · 1.00 · 1.00 |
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
| F07 | Exact word counts and acrostic | **1.00** | 1.00 · 1.00 · 1.00 |
| F08 | Character-exact acrostic instructions | **0.33** | 0.00 · 1.00 · 0.00 |
| F09 | Shortest project schedule with shared resources | **1.00** | 1.00 · 1.00 · 1.00 |
| G01 | Class points calculation | **1.00** | 1.00 · 1.00 · 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 · 1.00 · 1.00 |
| G03 | Compute what is supported, abstain on the rest | **1.00** | 1.00 · 1.00 · 1.00 |
| G04 | Applying a rulebook excerpt | **1.00** | 1.00 · 1.00 · 1.00 |
| G05 | Technical inspection with interacting rules | **1.00** | 1.00 · 1.00 · 1.00 |
| G06 | Conflicting service information | **1.00** | 1.00 · 1.00 · 1.00 |
| G07 | Championship standings under a full rulebook | **0.00** | 0.00 · 0.00 · 0.00 |
| G08 | True, false or cannot be determined | **0.67** | 1.00 · 1.00 · 0.00 |

## What was missed (check or test name × number of runs it failed in)

- **A18**: dependent_source_ma num 1.2237449606948285 ±0.002 or ±0.4% ×3; supply_power_mw num 268.08921427142116 ±0.002 or ±0.4% ×3; v1 num 12.829616072024118 ±0.002 or ±0.4% ×3; v2 num 7.030435326607608 ±0.002 or ±0.4% ×3; v3 num 5.850169152956118 ±0.002 or ±0.4% ×3; v4 num 4.582945405217951 ±0.002 or ±0.4% ×3; … +1 more
- **A19**: crc16_ccitt enum '9319' ×3; crc16_modbus enum '0ADF' ×1; crc8 enum '12' ×1
- **A20**: charge1_end_ms num 12.01596218165745 ±0.005 or ±0.4% ×1; charge3_end_ms num 49.30818494034906 ±0.005 or ±0.4% ×1; charge6_end_ms num 139.37939201991156 ±0.005 or ±0.4% ×1; v_at_120ms num 4.125396928757191 ±0.005 or ±0.4% ×1; v_at_60ms num 2.64336743522176 ±0.005 or ±0.4% ×1
- **B09**: engine_speed_rpm num 3332.5 ±0.01 or ±0.1% ×1
- **B12**: faults[component=W2].fault enum 'HIGH_RESISTANCE' ×1
- **C14**: multi_frame ×1; unknown_pid_stops_payload ×1
- **C15**: bay_order_and_capabilities ×1; bay_skipped_when_no_eligible_job ×1; empty ×1; high_priority_released_later_waits_for_free_bay ×1; priority_then_release_then_id ×1; release_times_advance_clock ×1; … +4 more
- **C17**: cycle_through_untaken_branch_and_range ×2; direct_arguments_are_converted ×1; functions_ignore_non_numbers_in_ranges ×1; lazy_if ×1; long_dependency_chain ×1; multi_letter_columns_and_reversed_range ×1; … +2 more
- **C19**: random_against_model ×2; many_gaps_stay_fast ×1; resize_keeps_alignment ×1; resize_prefers_staying_put ×1; resize_slides_down_over_itself ×1
- **C20**: newer_stock_covers_older_layers ×2; newest_layer_first ×2; order_is_day_then_id ×2; random_against_simulation ×2; [extract] ×1; no_sales ×1; … +4 more
- **D07**: ambiguous_time_uses_first_occurrence ×2; fall_back_is_longer ×2; multi_day_counts_days ×2; spring_forward_is_shorter ×2
- **D10**: get after invalidate starts a new load ×1; invalidate during a background refresh ×1; invalidated in-flight result is delivered but not stored ×1; old load finishing first does not disturb the new one ×1
- **D11**: crlf_and_lone_cr ×1
- **D12**: bad_lengths ×2; clean_frames ×2; corrupt_frame_then_good ×2; good_frame_hidden_inside_false_start ×2; longest_payload ×2; noise_between_frames ×2; … +2 more
- **E08**: gp_pct num 37.37 ±0.01 ×1; lines[line=L2].unit_retail num 12.99 ±0.001 ×1; total_retail num 1826.83 ±0.01 ×1
- **F08**: first letters spell BRAKE ×1; the letter s never appears ×1
- **G07**: final_order list ['Cruz', 'Boyd', 'Egan', 'Diaz', 'Ibsen', 'Jung', 'Frey', 'Hart', 'Gale', 'Ames'] ×3; team_totals.Dart num 142.5 ±0.001 ×3; team_totals.Apex num 132.0 ±0.001 ×2; team_totals.Bolt num 153.0 ±0.001 ×2; totals.Frey num 65.0 ±0.001 ×2; totals.Boyd num 76.0 ±0.001 ×1; … +2 more
- **G08**: answers list ['FALSE', 'UNDETERMINED', 'UNDETERMINED', 'TRUE', 'UNDETERMINED', 'TRUE', 'UNDETERMINED', 'FALSE', 'TRUE', 'UNDETERMINED', 'UNDETERMINED', 'FALSE'] ×1
