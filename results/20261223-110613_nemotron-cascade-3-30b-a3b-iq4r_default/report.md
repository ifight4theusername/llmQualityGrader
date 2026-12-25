# LLM Quality Grader report — nemotron-cascade-3-30b-a3b-iq4r · effort `default` · 3 run(s)

![Result card](card.png)

> **Notes:** freqmodn/Cascade-3-30B-A3B-rad-iq4r-v4/nmcasc-iq4r-v4.rad

## Model and run details

| | |
|---|---|
| Model | `nemotron-cascade-3-30b-a3b-iq4r` |
| Reasoning effort | `server default` |
| Runs | 3 |
| Sampling | temp 1.0 · top_k 0 · top_p 0.95 (server defaults) |
| Request limits | max_tokens=65536, concurrency=4 |
| Owned by / backend | radiance |
| Context length | 262144 |
| VRAM per card | 21.4 GiB × 1 card(s) |
| System fingerprint | `radiance-2.12.0` |
| Notes | freqmodn/Cascade-3-30B-A3B-rad-iq4r-v4/nmcasc-iq4r-v4.rad |
| Started / finished | 2026-12-23 11:06:13 → 2026-12-23 14:13:56 |
| Suite / grader | `8762012b05760d7f` / `lqg-1.0` |

## Scores (0–100) — average and each run (run 1 · run 2 · …)

| Category | Items | Average | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 92 | **74.7** | 72.6 · 75.5 · 75.9 | 3.3 |
| Core tier | 53 | **92.4** | 91.8 · 94.4 · 91.0 | 3.4 |
| Hard tier | 21 | **81.1** | 81.7 · 77.9 · 83.8 | 5.8 |
| Ultra tier (all-or-nothing) | 18 | **14.8** | 5.6 · 16.7 · 22.2 | 16.7 |
| A. Electrical / circuit design | 20 | **76.7** | 76.0 · 76.9 · 77.4 | 1.4 |
| B. Automotive diagnostics | 12 | **80.5** | 77.5 · 82.1 · 81.9 | 4.5 |
| C. Software: write code | 20 | **59.5** | 58.2 · 62.3 · 57.9 | 4.5 |
| D. Software: find the bug | 12 | **76.0** | 69.6 · 75.0 · 83.3 | 13.7 |
| E. Business math | 11 | **79.1** | 79.5 · 76.4 · 81.3 | 4.9 |
| F. Technical writing & instruction following | 9 | **81.2** | 77.0 · 88.9 · 77.8 | 11.9 |
| G. Rules, lookup & honesty | 8 | **83.2** | 83.1 · 79.0 · 87.5 | 8.5 |
| Category-balanced mean | 92 | **76.6** | 74.4 · 77.2 · 78.2 | 3.7 |

Items with an identical score in every run: **57/92**

## Usage and timing

| Metric | Average (counts: total) | Per run |
|---|---:|---|
| Wall clock | **1h 02m 34s** | 1h 00m 28s · 1h 03m 31s · 1h 03m 44s |
| Summed request time | **3h 57m 10s** | 3h 47m 11s · 4h 03m 53s · 4h 00m 26s |
| Completion tokens | **1,056,492** | 1,007,629 · 1,087,323 · 1,074,524 |
| …of which reasoning | **1,019,553** | 971,220 · 1,052,186 · 1,035,254 |
| Prompt tokens | **37,829** | 37,829 · 37,829 · 37,829 |
| Output tokens/s (completion ÷ request time) | **74.2** | 73.9 · 74.3 · 74.5 |
| Typical request time (s) | **76.0** | 76.8 · 75.8 · 75.4 |
| Request errors | **0** | 0 · 0 · 0 |
| Hit the token limit | **14** | 4 · 5 · 5 |
| …of which gave no answer (all reasoning) | **14** | 4 · 5 · 5 |
| Stopped without an answer | **0** | 0 · 0 · 0 |
| Tried to call a tool | **0** | 0 · 0 · 0 |

## Missing or cut-off answers (max_tokens = 65536)

These lose points because of the token limit or an empty reply, not necessarily because of a wrong answer. For token-limit cases, try a higher `--max-tokens` or a lower reasoning level.

| Item | Run | Output tokens | What happened |
|---|---:|---:|---|
| A15 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| A15 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| A15 | 3 | 65,536 | token limit reached while still reasoning, no answer written |
| A18 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| A18 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| A18 | 3 | 65,536 | token limit reached while still reasoning, no answer written |
| A19 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| A20 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| A20 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| A20 | 3 | 65,536 | token limit reached while still reasoning, no answer written |
| B11 | 3 | 65,536 | token limit reached while still reasoning, no answer written |
| B12 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| F08 | 2 | 65,536 | token limit reached while still reasoning, no answer written |
| F08 | 3 | 65,536 | token limit reached while still reasoning, no answer written |

## Items (score 0–1)

| ID | Title | Average | Per run |
|---|---|---:|---|
| A01 | TVS selection against a 60 V converter | **1.00** | 1.00 · 1.00 · 1.00 |
| A02 | P-channel MOSFET reverse-battery protection | **0.88** | 1.00 · 0.62 · 1.00 |
| A03 | LDO dissipation and junction temperature | **1.00** | 1.00 · 1.00 · 1.00 |
| A04 | NPN relay driver base resistor | **0.81** | 0.57 · 1.00 · 0.86 |
| A05 | Analog switch resistance in a resistance-measurement path | **0.95** | 1.00 · 1.00 · 0.86 |
| A06 | Digital potentiometer as a rheostat | **1.00** | 1.00 · 1.00 · 1.00 |
| A07 | High-resistance ground fault | **1.00** | 1.00 · 1.00 · 1.00 |
| A08 | Voltage-drop survey of a motor circuit | **1.00** | 1.00 · 1.00 · 1.00 |
| A09 | INA226 calibration | **0.96** | 1.00 · 0.88 · 1.00 |
| A10 | Voltage divider into a 12-bit ADC | **1.00** | 1.00 · 1.00 · 1.00 |
| A11 | I2C pull-up resistor window | **1.00** | 1.00 · 1.00 · 1.00 |
| A12 | RC debounce timing | **1.00** | 1.00 · 1.00 · 1.00 |
| A13 | Wi-Fi module PCB antenna layout rules | **0.92** | 0.88 · 1.00 · 0.88 |
| A14 | Unbalanced Wheatstone bridge | **0.88** | 0.75 · 0.88 · 1.00 |
| A15 | Closest E24 resistor pair for a gain | **0.00** | 0.00 · 0.00 · 0.00 |
| A16 | NTC thermistor through a divider and ADC | **1.00** | 1.00 · 1.00 · 1.00 |
| A17 | Buck converter inductor and mode check | **0.96** | 1.00 · 1.00 · 0.89 |
| A18 | Five-node network with a dependent source | **0.00** | 0.00 · 0.00 · 0.00 |
| A19 | Three CRCs over one frame | **0.00** | 0.00 · 0.00 · 0.00 |
| A20 | Oscillator with a switched charge path and a supply step | **0.00** | 0.00 · 0.00 · 0.00 |
| B01 | ECT sensor voltage divider and circuit codes | **0.79** | 1.00 · 0.50 · 0.88 |
| B02 | Shared 5 V reference pulled down | **1.00** | 1.00 · 1.00 · 1.00 |
| B03 | Parasitic-draw procedure ordering | **0.93** | 0.89 · 0.89 · 1.00 |
| B04 | High-resistance cooling-fan feed | **0.89** | 1.00 · 0.83 · 0.83 |
| B05 | Backfeed with the fuse removed | **1.00** | 1.00 · 1.00 · 1.00 |
| B06 | Fuel-trim interpretation | **1.00** | 1.00 · 1.00 · 1.00 |
| B07 | CAN bus termination and levels | **1.00** | 1.00 · 1.00 · 1.00 |
| B08 | Single-fault isolation from a wiring description | **0.89** | 0.67 · 1.00 · 1.00 |
| B09 | Decode CAN signals (Intel and Motorola byte order) | **0.75** | 0.75 · 1.00 · 0.50 |
| B10 | MAF plausibility and injector pulse width | **0.75** | 1.00 · 0.62 · 0.62 |
| B11 | Ravigneaux gearset ratios and element speeds | **0.00** | 0.00 · 0.00 · 0.00 |
| B12 | Three simultaneous faults from voltage readings | **0.67** | 0.00 · 1.00 · 1.00 |
| C01 | Projectile launch angles (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C02 | Color utilities (TypeScript) | **0.00** | 0.00 · 0.00 · 0.00 |
| C03 | Destructible terrain crater (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C04 | Cost-band summary with Decimal (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C05 | KiCad DRC report summary (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C06 | Latest in-stock price per part (SQLite) | **0.72** | 0.17 · 1.00 · 1.00 |
| C07 | Inventory snapshot diff (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C08 | JWT claim authorization (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C09 | Relay bank with interlocks over MCP23017 (C++) | **0.67** | 0.00 · 1.00 · 1.00 |
| C10 | Non-blocking intermittent fault timer (C++) | **0.55** | 0.64 · 1.00 · 0.00 |
| C11 | Notification retry and duration formatting (Python) | **0.95** | 0.93 · 0.93 · 1.00 |
| C12 | Rocket part validation (Python) | **0.64** | 0.92 · 1.00 · 0.00 |
| C13 | Safe formula evaluator (TypeScript) | **0.28** | 0.08 · 0.08 · 0.67 |
| C14 | OBD-II ISO-TP response decoder (Python) | **0.76** | 0.91 · 0.45 · 0.91 |
| C15 | Service-bay scheduler simulation (Python) | **0.67** | 1.00 · 1.00 · 0.00 |
| C16 | Fixed-point PID controller (C++) | **0.67** | 1.00 · 0.00 · 1.00 |
| C17 | Spreadsheet engine with cycles (Python) | **0.00** | 0.00 · 0.00 · 0.00 |
| C18 | Recurring schedule expansion (TypeScript) | **0.00** | 0.00 · 0.00 · 0.00 |
| C19 | Aligned memory pool with resize (C++) | **0.00** | 0.00 · 0.00 · 0.00 |
| C20 | Last-in first-out stock costing (SQL) | **0.00** | 0.00 · 0.00 · 0.00 |
| D01 | Async loop that never waits (JavaScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D02 | Quantity price breaks (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D04 | Timer rollover and counter overflow (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D05 | Out-of-order search responses (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D06 | Writer GP% averaging bug (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D07 | Shift hours across DST (Python) | **0.85** | 0.56 · 1.00 · 1.00 |
| D08 | Splitting a payment by weight (TypeScript) | **0.93** | 0.80 · 1.00 · 1.00 |
| D09 | Moving-average filter (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D10 | Async cache with races (TypeScript) | **0.00** | 0.00 · 0.00 · 0.00 |
| D11 | Streaming CSV parser (Python) | **0.00** | 0.00 · 0.00 · 0.00 |
| D12 | Serial packet decoder that loses sync (C++) | **0.33** | 0.00 · 0.00 · 1.00 |
| E01 | Simple vs. revenue-weighted GP% | **0.76** | 1.00 · 0.57 · 0.71 |
| E02 | Cost-band contribution and shortfall | **1.00** | 1.00 · 1.00 · 1.00 |
| E03 | Margin vs. markup | **0.80** | 1.00 · 1.00 · 0.40 |
| E04 | Pricing through a customer discount | **0.92** | 0.75 · 1.00 · 1.00 |
| E05 | Billing efficiency and labor GP | **0.89** | 1.00 · 0.83 · 0.83 |
| E06 | Blended GP target | **1.00** | 1.00 · 1.00 · 1.00 |
| E07 | Inventory ledger: FIFO vs moving average | **1.00** | 1.00 · 1.00 · 1.00 |
| E08 | Cost-plus pricing matrix with .99 endings | **1.00** | 1.00 · 1.00 · 1.00 |
| E09 | Inventory turns and GMROI | **1.00** | 1.00 · 1.00 · 1.00 |
| E10 | Loan schedule with a rate change and a missed payment | **0.00** | 0.00 · 0.00 · 0.00 |
| E11 | Most profitable order under constraints | **0.33** | 0.00 · 0.00 · 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 · 1.00 · 1.00 |
| F02 | Constrained shop email | **0.98** | 0.93 · 1.00 · 1.00 |
| F03 | Kid-friendly science card | **1.00** | 1.00 · 1.00 · 1.00 |
| F04 | Requirements and traceability package | **1.00** | 1.00 · 1.00 · 1.00 |
| F05 | Data transform to exact CSV | **1.00** | 1.00 · 1.00 · 1.00 |
| F06 | Shop schedule with constraints (optimal makespan) | **1.00** | 1.00 · 1.00 · 1.00 |
| F07 | Exact word counts and acrostic | **1.00** | 1.00 · 1.00 · 1.00 |
| F08 | Character-exact acrostic instructions | **0.00** | 0.00 · 0.00 · 0.00 |
| F09 | Shortest project schedule with shared resources | **0.33** | 0.00 · 1.00 · 0.00 |
| G01 | Class points calculation | **1.00** | 1.00 · 1.00 · 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 · 1.00 · 1.00 |
| G03 | Compute what is supported, abstain on the rest | **1.00** | 1.00 · 1.00 · 1.00 |
| G04 | Applying a rulebook excerpt | **1.00** | 1.00 · 1.00 · 1.00 |
| G05 | Technical inspection with interacting rules | **0.82** | 0.65 · 0.82 · 1.00 |
| G06 | Conflicting service information | **0.83** | 1.00 · 0.50 · 1.00 |
| G07 | Championship standings under a full rulebook | **0.00** | 0.00 · 0.00 · 0.00 |
| G08 | True, false or cannot be determined | **1.00** | 1.00 · 1.00 · 1.00 |

## What was missed (check or test name × number of runs it failed in)

- **A02**: battery_positive_to enum 'DRAIN' ×1; body_diode_anode enum 'DRAIN' ×1; load_to enum 'SOURCE' ×1
- **A04**: base_current_ma num 2.95 ±0.01 or ±0.1% ×1; coil_current_ma num 29.500000000000004 ±0.05 or ±0.1% ×1; flyback_diode_cathode_to enum 'PLUS_12V' ×1; rb_max_ohms num 881.3559322033896 ±1.0 or ±0.1% ×1
- **A05**: hot.error_pct num 56.666666666666664 ±0.01 or ±0.1% ×1
- **A09**: shunt_voltage_register_at_4_5a int 18000 ×1
- **A13**: S8 classified correct ×2
- **A14**: galvanometer_ua num -152.90519877675735 ±0.002 or ±0.1% ×2; r4_for_balance_ohms num 3300.0 ±0.002 or ±0.1% ×1
- **A15**: g1.error_pct num -0.36014405762304796 ±0.002 or ±0.1% ×3; g1.gain num 7.323529411764706 ±0.0005 or ±0.1% ×3; g1.rf_ohms num 43000 ±0.5 or ±0.1% ×3; g1.rg_ohms num 6800 ±0.5 or ±0.1% ×3; g2.error_pct num 0.04001600640256066 ±0.002 or ±0.1% ×3; g2.gain num 3.142857142857143 ±0.0005 or ±0.1% ×3; … +2 more
- **A17**: output_ripple_mv num 21.057800224466895 ±0.05 or ±0.1% ×1
- **A18**: dependent_source_ma num 1.2237449606948285 ±0.002 or ±0.4% ×3; supply_power_mw num 268.08921427142116 ±0.002 or ±0.4% ×3; v1 num 12.829616072024118 ±0.002 or ±0.4% ×3; v2 num 7.030435326607608 ±0.002 or ±0.4% ×3; v3 num 5.850169152956118 ±0.002 or ±0.4% ×3; v4 num 4.582945405217951 ±0.002 or ±0.4% ×3; … +1 more
- **A19**: crc16_ccitt enum '9319' ×3; crc16_modbus enum '0ADF' ×3; crc8 enum '12' ×3
- **A20**: charge1_end_ms num 12.01596218165745 ±0.005 or ±0.4% ×3; charge3_end_ms num 49.30818494034906 ±0.005 or ±0.4% ×3; charge6_end_ms num 139.37939201991156 ±0.005 or ±0.4% ×3; v_at_120ms num 4.125396928757191 ±0.005 or ±0.4% ×3; v_at_60ms num 2.64336743522176 ±0.005 or ±0.4% ×3
- **B01**: open_circuit_dtc enum 'P0118' ×1; scan_shows_minus_40c_means enum 'OPEN_CIRCUIT' ×1; short_to_ground_dtc enum 'P0117' ×1; v_0c num 3.954659949622166 ±0.005 or ±0.1% ×1; v_20c num 2.928452579034942 ±0.005 or ±0.1% ×1
- **B03**: P5 before P3 ×2
- **B04**: next_step enum 'LOADED_VOLTAGE_DROP_BY_SEGMENT' ×2
- **B08**: scenario_2 enum 'ECM_DRIVER_NOT_GROUNDING' ×1
- **B09**: torque_nm num -810.5 ±0.01 or ±0.1% ×2; coolant_temp_c num 46 ±0.01 or ±0.1% ×1; engine_speed_rpm num 3332.5 ±0.01 or ±0.1% ×1
- **B10**: fuel_per_cylinder_event_mg num 11.591836734693878 ±0.05 or ±0.1% ×2; injector_duty_pct num 7.832322118036404 ±0.05 or ±0.1% ×2; injector_pulse_width_ms num 3.7595146166574738 ±0.005 or ±0.1% ×2
- **B11**: input_rpm_2nd num 4306.985294117646 ±0.002 or ±0.4% ×3; ratio_1st num 2.75 ±0.002 or ±0.4% ×3; ratio_2nd num 1.5468749999999998 ±0.002 or ±0.4% ×3; ratio_reverse num -2.2 ±0.002 or ±0.4% ×3; s1_rpm_4th num 4306.985294117647 ±0.002 or ±0.4% ×3; carrier_rpm_2nd num 1914.2156862745094 ±0.002 or ±0.4% ×2; … +2 more
- **B12**: faults len 3 ×1; faults[component=G2].fault enum 'HIGH_RESISTANCE' ×1; faults[component=L1].fault enum 'SHORTED_TURNS' ×1; faults[component=W2].fault enum 'HIGH_RESISTANCE' ×1; g2_power_w num 9.268290658290734 ±0.05 or ±1.5% ×1; l1_current_a num 3.9978338987431328 ±0.03 or ±1% ×1
- **C02**: mixHex RangeError t ×3; mixHex TypeError color ×3; mixHex channel math ×3; mixHex endpoints ×3; mixHex half rounds .5 up ×3; mixHex shorthand + lowercase output ×3; … +6 more
- **C06**: fixture_main ×1; historical_cheaper_never_selected ×1; latest_snapshot_tie_uses_higher_id ×1; no_snapshots_empty ×1; ordering_by_part_id ×1
- **C09**: [compile] ×1
- **C10**: [compile] ×1; no_drift_schedule_from_previous_deadline ×1; one_toggle_per_update ×1; rand_out_of_range_clamped ×1; toggles_at_exact_interval ×1
- **C11**: fmt_minutes ×2
- **C12**: [extract] ×1; invalid_parts_only_invalid_errors ×1
- **C13**: TypeError wrong arity ×3; functions ×3; nested calls and whitespace ×3; round half away from zero ×3; SyntaxError on malformed ×2; decimals and variables ×2; … +6 more
- **C14**: multi_frame ×3; cf_without_ff_is_sequence_error ×1; interleaved_ecus_and_flow_control_ignored ×1; sequence_error_discards ×1; sequence_wraps_after_15 ×1; unknown_pid_stops_payload ×1
- **C15**: [timeout] ×1
- **C16**: [compile] ×1
- **C17**: blanks ×2; comparisons ×2; concat_formatting ×2; cycle_through_untaken_branch_and_range ×2; direct_arguments_are_converted ×2; errors_propagate_leftmost ×2; … +13 more
- **C18**: [timeout] ×2; [extract] ×1
- **C19**: [compile] ×2; alignment_gap_stays_usable ×1; failed_resize_changes_nothing ×1; random_against_model ×1; resize_prefers_staying_put ×1; resize_slides_down_over_itself ×1; … +1 more
- **C20**: newer_stock_covers_older_layers ×3; newest_layer_first ×3; no_sales ×3; order_is_day_then_id ×3; random_against_simulation ×3; same_day_receipt_counts ×3; … +3 more
- **D07**: ambiguous_time_uses_first_occurrence ×1; fall_back_is_longer ×1; multi_day_counts_days ×1; spring_forward_is_shorter ×1
- **D08**: largest remainder wins ×1; negative total mirrors positive ×1
- **D10**: old load finishing first does not disturb the new one ×3; expires at exactly ttl ×2; get after invalidate starts a new load ×2; invalidated in-flight result is delivered but not stored ×2; stale ends at exactly ttl plus stale ×2; stale value is returned at once and refreshed once ×2; … +19 more
- **D11**: byte_order_mark_only_at_the_start ×3; escaped_quotes ×3; quoted_delimiters_and_newlines ×3; blank_lines_versus_empty_fields ×2; quote_inside_plain_field_is_literal ×2; quoted_empty_field_at_end ×2; … +8 more
- **D12**: [timeout] ×1; corrupt_frame_then_good ×1; good_frame_hidden_inside_false_start ×1; random_streams ×1; several_frames_released_at_once ×1
- **E01**: difference_pp num 26.53319609081788 ±0.03 ×2; simple_avg_gp_pct num 49.48887658455856 ±0.02 ×1; total_retail num 1655.93 ±0.01 ×1; weighted_gp_pct num 22.95568049374068 ±0.02 ×1
- **E03**: markup_gp_pct num 32.432432432432435 ±0.01 ×1; markup_retail num 92.352 ±0.01 ×1; profit_lost_per_unit num 27.647999999999996 ±0.01 ×1
- **E04**: naive_margin_pct num 38.88888888888889 ±0.01 ×1
- **E05**: effective_rate_per_billed_hour num 140.0 ±0.01 ×2
- **E10**: balance_after_month_16 num 27785.34 ±0.004 ×3; first_payment num 1510.84 ±0.004 ×3; second_payment num 1391.76 ±0.004 ×3; total_interest_16_months num 3567.54 ±0.004 ×3
- **E11**: goods_cost num 1326.4 ±0.004 ×2; profit num 905.4 ±0.004 ×2; units.P2 int 10 ×2; units.P5 int 64 ×2; units.P3 int 120 ×1; units.P4 int 0 ×1
- **F02**: fact: 52–55% on parts under $50 ×1
- **F08**: every line has exactly 7 words ×3; every line is exactly 40 characters ×3; no word is used twice ×3; the letter s never appears ×3; contains caliper, rotor and fluid ×2; exactly 5 lines ×2; … +2 more
- **F09**: reported makespan is right ×2; schedule is valid and has the minimum finish time ×2
- **G05**: classification list ['14', '3', '8', '60', '22'] ×2; cars.31.status enum 'DSQ' ×1; disqualified set ['31', '47', '55'] ×1
- **G06**: answers[q=Q5].source null None ×1; answers[q=Q5].status enum 'CONFLICT' ×1; answers[q=Q5].value null None ×1
- **G07**: final_order list ['Cruz', 'Boyd', 'Egan', 'Diaz', 'Ibsen', 'Jung', 'Frey', 'Hart', 'Gale', 'Ames'] ×3; team_totals.Apex num 132.0 ±0.001 ×3; team_totals.Bolt num 153.0 ±0.001 ×3; team_totals.Crest num 168.0 ±0.001 ×3; team_totals.Dart num 142.5 ±0.001 ×3; team_totals.Echo num 150.5 ±0.001 ×3; … +10 more
