# LLM Quality Grader report — qwen4-35b-a3b · effort `xhigh` · 3 run(s)

![Result card](card.png)

> **Notes:** davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4

## Model and run details

| | |
|---|---|
| Model | `qwen4-35b-a3b` |
| Reasoning effort | `xhigh` |
| Runs | 3 |
| Sampling | temp 1.0 · top_k 20 · top_p 0.95 (server defaults) |
| Request limits | max_tokens=65536, concurrency=4 |
| Owned by / backend | radiance |
| Context length | 200000 |
| Supported efforts | none, minimal, low, high, xhigh |
| VRAM per card | 28.2 GiB × 1 card(s) |
| System fingerprint | `radiance-2.12.0` |
| Notes | davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4 |
| Started / finished | 2026-12-23 16:44:54 → 2026-12-23 18:08:09 |
| Suite / grader | `8762012b05760d7f` / `lqg-1.0` |

## Scores (0–100) — average and each run (run 1 · run 2 · …)

| Category | Items | Average | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 92 | **88.8** | 90.7 · 85.8 · 90.0 | 4.9 |
| Core tier | 53 | **99.2** | 100.0 · 98.7 · 98.9 | 1.3 |
| Hard tier | 21 | **94.3** | 97.2 · 88.6 · 97.2 | 8.6 |
| Ultra tier (all-or-nothing) | 18 | **51.9** | 55.6 · 44.4 · 55.6 | 11.1 |
| A. Electrical / circuit design | 20 | **82.5** | 85.0 · 80.0 · 82.5 | 5.0 |
| B. Automotive diagnostics | 12 | **99.7** | 100.0 · 99.0 · 100.0 | 1.0 |
| C. Software: write code | 20 | **83.7** | 85.0 · 76.5 · 89.6 | 13.1 |
| D. Software: find the bug | 12 | **85.6** | 88.0 · 81.0 · 88.0 | 6.9 |
| E. Business math | 11 | **100.0** | 100.0 · 100.0 · 100.0 | 0.0 |
| F. Technical writing & instruction following | 9 | **91.5** | 98.3 · 88.9 · 87.2 | 11.1 |
| G. Rules, lookup & honesty | 8 | **87.5** | 87.5 · 87.5 · 87.5 | 0.0 |
| Category-balanced mean | 92 | **90.1** | 92.0 · 87.6 · 90.7 | 4.4 |

Items with an identical score in every run: **78/92**

## Usage and timing

| Metric | Average (counts: total) | Per run |
|---|---:|---|
| Wall clock | **27m 45s** | 26m 31s · 29m 12s · 27m 31s |
| Summed request time | **1h 47m 11s** | 1h 43m 10s · 1h 52m 33s · 1h 45m 50s |
| Completion tokens | **968,787** | 894,796 · 1,042,628 · 968,936 |
| …of which reasoning | **924,868** | 849,680 · 998,691 · 926,233 |
| Prompt tokens | **38,655** | 38,655 · 38,655 · 38,655 |
| Output tokens/s (completion ÷ request time) | **150.5** | 144.6 · 154.4 · 152.6 |
| Typical request time (s) | **16.6** | 13.3 · 17.0 · 19.7 |
| Request errors | **0** | 0 · 0 · 0 |
| Hit the token limit | **11** | 2 · 5 · 4 |
| …of which gave no answer (all reasoning) | **11** | 2 · 5 · 4 |
| Stopped without an answer | **0** | 0 · 0 · 0 |
| Tried to call a tool | **0** | 0 · 0 · 0 |

## Missing or cut-off answers (max_tokens = 65536)

These lose points because of the token limit or an empty reply, not necessarily because of a wrong answer. For token-limit cases, try a higher `--max-tokens` or a lower reasoning level.

| Item | Run | Output tokens | What happened |
|---|---:|---:|---|
| A16 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| A18 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| A18 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| A18 | 3 | 65,536 | token limit reached while still reasoning, no answer written |
| A19 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| A19 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| A19 | 3 | 65,536 | token limit reached while still reasoning, no answer written |
| A20 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| C20 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| C20 | 3 | 65,536 | token limit reached while still reasoning, no answer written |
| F08 | 3 | 65,536 | token limit reached while still reasoning, no answer written |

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
| A12 | RC debounce timing | **0.83** | 1.00 · 1.00 · 0.50 |
| A13 | Wi-Fi module PCB antenna layout rules | **1.00** | 1.00 · 1.00 · 1.00 |
| A14 | Unbalanced Wheatstone bridge | **1.00** | 1.00 · 1.00 · 1.00 |
| A15 | Closest E24 resistor pair for a gain | **1.00** | 1.00 · 1.00 · 1.00 |
| A16 | NTC thermistor through a divider and ADC | **0.67** | 1.00 · 0.00 · 1.00 |
| A17 | Buck converter inductor and mode check | **1.00** | 1.00 · 1.00 · 1.00 |
| A18 | Five-node network with a dependent source | **0.00** | 0.00 · 0.00 · 0.00 |
| A19 | Three CRCs over one frame | **0.00** | 0.00 · 0.00 · 0.00 |
| A20 | Oscillator with a switched charge path and a supply step | **0.00** | 0.00 · 0.00 · 0.00 |
| B01 | ECT sensor voltage divider and circuit codes | **1.00** | 1.00 · 1.00 · 1.00 |
| B02 | Shared 5 V reference pulled down | **1.00** | 1.00 · 1.00 · 1.00 |
| B03 | Parasitic-draw procedure ordering | **1.00** | 1.00 · 1.00 · 1.00 |
| B04 | High-resistance cooling-fan feed | **1.00** | 1.00 · 1.00 · 1.00 |
| B05 | Backfeed with the fuse removed | **1.00** | 1.00 · 1.00 · 1.00 |
| B06 | Fuel-trim interpretation | **1.00** | 1.00 · 1.00 · 1.00 |
| B07 | CAN bus termination and levels | **1.00** | 1.00 · 1.00 · 1.00 |
| B08 | Single-fault isolation from a wiring description | **1.00** | 1.00 · 1.00 · 1.00 |
| B09 | Decode CAN signals (Intel and Motorola byte order) | **0.96** | 1.00 · 0.88 · 1.00 |
| B10 | MAF plausibility and injector pulse width | **1.00** | 1.00 · 1.00 · 1.00 |
| B11 | Ravigneaux gearset ratios and element speeds | **1.00** | 1.00 · 1.00 · 1.00 |
| B12 | Three simultaneous faults from voltage readings | **1.00** | 1.00 · 1.00 · 1.00 |
| C01 | Projectile launch angles (TypeScript) | **0.88** | 1.00 · 0.64 · 1.00 |
| C02 | Color utilities (TypeScript) | **0.89** | 1.00 · 0.67 · 1.00 |
| C03 | Destructible terrain crater (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C04 | Cost-band summary with Decimal (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C05 | KiCad DRC report summary (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C06 | Latest in-stock price per part (SQLite) | **1.00** | 1.00 · 1.00 · 1.00 |
| C07 | Inventory snapshot diff (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C08 | JWT claim authorization (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C09 | Relay bank with interlocks over MCP23017 (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C10 | Non-blocking intermittent fault timer (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C11 | Notification retry and duration formatting (Python) | **0.98** | 1.00 · 1.00 · 0.93 |
| C12 | Rocket part validation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C13 | Safe formula evaluator (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C15 | Service-bay scheduler simulation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C16 | Fixed-point PID controller (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C17 | Spreadsheet engine with cycles (Python) | **0.00** | 0.00 · 0.00 · 0.00 |
| C18 | Recurring schedule expansion (TypeScript) | **0.67** | 1.00 · 0.00 · 1.00 |
| C19 | Aligned memory pool with resize (C++) | **0.33** | 0.00 · 0.00 · 1.00 |
| C20 | Last-in first-out stock costing (SQL) | **0.00** | 0.00 · 0.00 · 0.00 |
| D01 | Async loop that never waits (JavaScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D02 | Quantity price breaks (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D04 | Timer rollover and counter overflow (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D05 | Out-of-order search responses (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D06 | Writer GP% averaging bug (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D07 | Shift hours across DST (Python) | **0.56** | 0.56 · 0.56 · 0.56 |
| D08 | Splitting a payment by weight (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D09 | Moving-average filter (C++) | **0.72** | 1.00 · 0.17 · 1.00 |
| D10 | Async cache with races (TypeScript) | **0.67** | 1.00 · 0.00 · 1.00 |
| D11 | Streaming CSV parser (Python) | **0.67** | 0.00 · 1.00 · 1.00 |
| D12 | Serial packet decoder that loses sync (C++) | **0.67** | 1.00 · 1.00 · 0.00 |
| E01 | Simple vs. revenue-weighted GP% | **1.00** | 1.00 · 1.00 · 1.00 |
| E02 | Cost-band contribution and shortfall | **1.00** | 1.00 · 1.00 · 1.00 |
| E03 | Margin vs. markup | **1.00** | 1.00 · 1.00 · 1.00 |
| E04 | Pricing through a customer discount | **1.00** | 1.00 · 1.00 · 1.00 |
| E05 | Billing efficiency and labor GP | **1.00** | 1.00 · 1.00 · 1.00 |
| E06 | Blended GP target | **1.00** | 1.00 · 1.00 · 1.00 |
| E07 | Inventory ledger: FIFO vs moving average | **1.00** | 1.00 · 1.00 · 1.00 |
| E08 | Cost-plus pricing matrix with .99 endings | **1.00** | 1.00 · 1.00 · 1.00 |
| E09 | Inventory turns and GMROI | **1.00** | 1.00 · 1.00 · 1.00 |
| E10 | Loan schedule with a rate change and a missed payment | **1.00** | 1.00 · 1.00 · 1.00 |
| E11 | Most profitable order under constraints | **1.00** | 1.00 · 1.00 · 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 · 1.00 · 1.00 |
| F02 | Constrained shop email | **1.00** | 1.00 · 1.00 · 1.00 |
| F03 | Kid-friendly science card | **1.00** | 1.00 · 1.00 · 1.00 |
| F04 | Requirements and traceability package | **1.00** | 1.00 · 1.00 · 1.00 |
| F05 | Data transform to exact CSV | **1.00** | 1.00 · 1.00 · 1.00 |
| F06 | Shop schedule with constraints (optimal makespan) | **1.00** | 1.00 · 1.00 · 1.00 |
| F07 | Exact word counts and acrostic | **0.90** | 0.85 · 1.00 · 0.85 |
| F08 | Character-exact acrostic instructions | **0.33** | 1.00 · 0.00 · 0.00 |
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

- **A12**: c_for_5ms_nf num 415.2917725412687 ±0.5 or ±0.1% ×1; c_selected_nf num 470 ±0.01 or ±0.1% ×1; t_cross_ms num 1.203972804325936 ±0.005 or ±0.1% ×1
- **A16**: code_at_80c = 3633 or 3634 ×1; r_at_80c_ohms num 1270.3202348436205 ±1.0 or ±0.1% ×1; r_ntc_ohms num 5082.8729281767955 ±1.0 or ±0.1% ×1; self_heat_error_c num 0.1815 ±0.001 or ±0.1% ×1; self_heat_power_mw num 0.27225 ±0.001 or ±0.1% ×1; temp_c num 41.04884974563316 ±0.05 or ±0.1% ×1; … +1 more
- **A18**: dependent_source_ma num 1.2237449606948285 ±0.002 or ±0.4% ×3; supply_power_mw num 268.08921427142116 ±0.002 or ±0.4% ×3; v1 num 12.829616072024118 ±0.002 or ±0.4% ×3; v2 num 7.030435326607608 ±0.002 or ±0.4% ×3; v3 num 5.850169152956118 ±0.002 or ±0.4% ×3; v4 num 4.582945405217951 ±0.002 or ±0.4% ×3; … +1 more
- **A19**: crc16_ccitt enum '9319' ×3; crc16_modbus enum '0ADF' ×3; crc8 enum '12' ×3
- **A20**: charge3_end_ms num 49.30818494034906 ±0.005 or ±0.4% ×3; charge6_end_ms num 139.37939201991156 ±0.005 or ±0.4% ×3; v_at_120ms num 4.125396928757191 ±0.005 or ±0.4% ×3; v_at_60ms num 2.64336743522176 ±0.005 or ±0.4% ×3; charge1_end_ms num 12.01596218165745 ±0.005 or ±0.4% ×2
- **B09**: engine_speed_rpm num 3332.5 ±0.01 or ±0.1% ×1
- **C01**: degrees not radians ×1; flat ground two angles ascending ×1; lunar gravity ×1; raised target ×1
- **C02**: mixHex channel math ×1; mixHex endpoints ×1; mixHex half rounds .5 up ×1; mixHex shorthand + lowercase output ×1
- **C11**: fmt_hours ×1
- **C17**: blanks ×2; comparisons ×2; direct_arguments_are_converted ×2; functions_ignore_non_numbers_in_ranges ×2; concat_formatting ×1; cycle_through_untaken_branch_and_range ×1; … +8 more
- **C18**: count is anchored at start, not the window ×1; daily byDay skips do not use up count ×1; daily interval and count ×1; does not modify its input ×1; exclude uses the unshifted date ×1; exclusions still use up count ×1; … +15 more
- **C19**: [compile] ×1; random_against_model ×1; resize_keeps_alignment ×1; resize_slides_down_over_itself ×1
- **C20**: [extract] ×2; newer_stock_covers_older_layers ×1; newest_layer_first ×1; order_is_day_then_id ×1; random_against_simulation ×1; shortfall_is_lost_not_backordered ×1
- **D07**: ambiguous_time_uses_first_occurrence ×3; fall_back_is_longer ×3; multi_day_counts_days ×3; spring_forward_is_shorter ×3
- **D09**: clear_resets_everything ×1; round_half_away_from_zero ×1; sum_does_not_overflow_int16 ×1; window_evicts_oldest ×1; window_of_one ×1
- **D10**: least recently used is evicted ×1
- **D11**: blank_lines_versus_empty_fields ×1; byte_order_mark_only_at_the_start ×1; crlf_and_lone_cr ×1; escaped_quotes ×1; feeders_are_independent ×1; last_row_without_newline ×1; … +5 more
- **D12**: bad_lengths ×1; clean_frames ×1; corrupt_frame_then_good ×1; good_frame_hidden_inside_false_start ×1; longest_payload ×1; noise_between_frames ×1; … +2 more
- **F07**: first letters spell FUSES ×2
- **F08**: every line is exactly 40 characters ×2; only letters, single spaces and a final period ×2; contains caliper, rotor and fluid ×1; every line has exactly 7 words ×1; exactly 5 lines ×1; first letters spell BRAKE ×1; … +2 more
- **G07**: final_order list ['Cruz', 'Boyd', 'Egan', 'Diaz', 'Ibsen', 'Jung', 'Frey', 'Hart', 'Gale', 'Ames'] ×3; team_totals.Dart num 142.5 ±0.001 ×3; totals.Diaz num 76.0 ±0.001 ×3; team_totals.Bolt num 153.0 ±0.001 ×2; team_totals.Echo num 150.5 ±0.001 ×2; totals.Egan num 76.0 ±0.001 ×2; … +6 more
