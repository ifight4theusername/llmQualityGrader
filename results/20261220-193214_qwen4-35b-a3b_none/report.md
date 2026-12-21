# LLM Quality Grader report — qwen4-35b-a3b · effort `none` · 2 run(s)

![Result card](card.png)

> **Notes:** validation run (concurrency 4)

## Model and run details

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

## Scores (0–100) — median and each run (run 1 · run 2 · …)

| Category | Items | Median | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 74 | **83.7** | 85.2 · 82.2 | 3.0 |
| Core tier | 53 | **90.9** | 92.2 · 89.6 | 2.6 |
| Hard tier | 21 | **65.6** | 67.6 · 63.5 | 4.1 |
| A. Electrical / circuit design | 17 | **69.3** | 73.4 · 65.3 | 8.1 |
| B. Automotive diagnostics | 10 | **82.3** | 84.6 · 80.0 | 4.6 |
| C. Software: write code | 16 | **98.6** | 97.7 · 99.4 | 1.7 |
| D. Software: find the bug | 9 | **95.1** | 95.1 · 95.1 | 0.0 |
| E. Business math | 9 | **81.9** | 84.7 · 79.0 | 5.6 |
| F. Technical writing & instruction following | 7 | **81.4** | 81.9 · 80.9 | 1.0 |
| G. Rules, lookup & honesty | 6 | **75.9** | 76.6 · 75.2 | 1.4 |
| Category-balanced mean | 74 | **83.5** | 84.9 · 82.1 | 2.7 |

Items with an identical score in every run: **58/74**

## Usage and timing

| Metric | Median (counts: total) | Per run |
|---|---:|---|
| Wall clock | **0m 58s** | 0m 58s · 0m 58s |
| Summed request time | **3m 43s** | 3m 46s · 3m 41s |
| Completion tokens | **30,764** | 30,865 · 30,664 |
| …of which reasoning | **—** | — · — |
| Prompt tokens | **27,421** | 27,421 · 27,421 |
| Output tokens/s (completion ÷ request time) | **137.7** | 136.6 · 138.8 |
| Median request latency (s) | **1.8** | 2.2 · 1.4 |
| Request errors | **0** | 0 · 0 |
| Hit the token limit | **0** | 0 · 0 |
| …of which gave no answer (all reasoning) | **0** | 0 · 0 |
| Stopped without an answer | **0** | 0 · 0 |

## Items (score 0–1)

| ID | Title | Median | Per run |
|---|---|---:|---|
| A01 | TVS selection against a 60 V converter | **1.00** | 1.00 · 1.00 |
| A02 | P-channel MOSFET reverse-battery protection | **0.75** | 0.75 · 0.75 |
| A03 | LDO dissipation and junction temperature | **0.89** | 0.89 · 0.89 |
| A04 | NPN relay driver base resistor | **1.00** | 1.00 · 1.00 |
| A05 | Analog switch resistance in a resistance-measurement path | **1.00** | 1.00 · 1.00 |
| A06 | Digital potentiometer as a rheostat | **1.00** | 1.00 · 1.00 |
| A07 | High-resistance ground fault | **0.57** | 1.00 · 0.14 |
| A08 | Voltage-drop survey of a motor circuit | **0.86** | 0.86 · 0.86 |
| A09 | INA226 calibration | **0.75** | 0.75 · 0.75 |
| A10 | Voltage divider into a 12-bit ADC | **0.64** | 0.86 · 0.43 |
| A11 | I2C pull-up resistor window | **0.60** | 0.60 · 0.60 |
| A12 | RC debounce timing | **0.75** | 0.67 · 0.83 |
| A13 | Wi-Fi module PCB antenna layout rules | **1.00** | 1.00 · 1.00 |
| A14 | Unbalanced Wheatstone bridge | **0.06** | 0.00 · 0.12 |
| A15 | Closest E24 resistor pair for a gain | **0.25** | 0.00 · 0.50 |
| A16 | NTC thermistor through a divider and ADC | **0.44** | 0.78 · 0.11 |
| A17 | Buck converter inductor and mode check | **0.22** | 0.33 · 0.11 |
| B01 | ECT sensor voltage divider and circuit codes | **0.50** | 0.62 · 0.38 |
| B02 | Shared 5 V reference pulled down | **1.00** | 1.00 · 1.00 |
| B03 | Parasitic-draw procedure ordering | **1.00** | 1.00 · 1.00 |
| B04 | High-resistance cooling-fan feed | **0.92** | 0.83 · 1.00 |
| B05 | Backfeed with the fuse removed | **1.00** | 1.00 · 1.00 |
| B06 | Fuel-trim interpretation | **1.00** | 1.00 · 1.00 |
| B07 | CAN bus termination and levels | **1.00** | 1.00 · 1.00 |
| B08 | Single-fault isolation from a wiring description | **1.00** | 1.00 · 1.00 |
| B09 | Decode CAN signals (Intel and Motorola byte order) | **0.25** | 0.25 · 0.25 |
| B10 | MAF plausibility and injector pulse width | **0.56** | 0.75 · 0.38 |
| C01 | Projectile launch angles (TypeScript) | **1.00** | 1.00 · 1.00 |
| C02 | Color utilities (TypeScript) | **1.00** | 1.00 · 1.00 |
| C03 | Destructible terrain crater (TypeScript) | **1.00** | 1.00 · 1.00 |
| C04 | Cost-band summary with Decimal (Python) | **1.00** | 1.00 · 1.00 |
| C05 | KiCad DRC report summary (Python) | **1.00** | 1.00 · 1.00 |
| C06 | Latest in-stock price per part (SQLite) | **1.00** | 1.00 · 1.00 |
| C07 | Inventory snapshot diff (TypeScript) | **1.00** | 1.00 · 1.00 |
| C08 | JWT claim authorization (TypeScript) | **1.00** | 1.00 · 1.00 |
| C09 | Relay bank with interlocks over MCP23017 (C++) | **0.90** | 0.80 · 1.00 |
| C10 | Non-blocking intermittent fault timer (C++) | **1.00** | 1.00 · 1.00 |
| C11 | Notification retry and duration formatting (Python) | **0.96** | 0.93 · 1.00 |
| C12 | Rocket part validation (Python) | **1.00** | 1.00 · 1.00 |
| C13 | Safe formula evaluator (TypeScript) | **1.00** | 1.00 · 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **0.91** | 0.91 · 0.91 |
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
| E01 | Simple vs. revenue-weighted GP% | **0.86** | 1.00 · 0.71 |
| E02 | Cost-band contribution and shortfall | **1.00** | 1.00 · 1.00 |
| E03 | Margin vs. markup | **1.00** | 1.00 · 1.00 |
| E04 | Pricing through a customer discount | **1.00** | 1.00 · 1.00 |
| E05 | Billing efficiency and labor GP | **1.00** | 1.00 · 1.00 |
| E06 | Blended GP target | **0.60** | 0.60 · 0.60 |
| E07 | Inventory ledger: FIFO vs moving average | **0.22** | 0.33 · 0.11 |
| E08 | Cost-plus pricing matrix with .99 endings | **0.69** | 0.69 · 0.69 |
| E09 | Inventory turns and GMROI | **1.00** | 1.00 · 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 · 1.00 |
| F02 | Constrained shop email | **0.97** | 1.00 · 0.93 |
| F03 | Kid-friendly science card | **0.89** | 0.89 · 0.89 |
| F04 | Requirements and traceability package | **1.00** | 1.00 · 1.00 |
| F05 | Data transform to exact CSV | **0.50** | 0.50 · 0.50 |
| F06 | Shop schedule with constraints (optimal makespan) | **0.73** | 0.73 · 0.73 |
| F07 | Exact word counts and acrostic | **0.62** | 0.62 · 0.62 |
| G01 | Class points calculation | **1.00** | 1.00 · 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 · 1.00 |
| G03 | Compute what is supported, abstain on the rest | **1.00** | 1.00 · 1.00 |
| G04 | Applying a rulebook excerpt | **0.29** | 0.33 · 0.25 |
| G05 | Technical inspection with interacting rules | **0.76** | 0.76 · 0.76 |
| G06 | Conflicting service information | **0.50** | 0.50 · 0.50 |

## What was missed (check or test name × number of runs it failed in)

- **A02**: battery_positive_to enum 'DRAIN' ×2; load_to enum 'SOURCE' ×2
- **A03**: max_current_9v_a num 0.3313840155945419 ±0.001 or ±0.1% ×2
- **A07**: current_a num 2.6037735849056607 ±0.01 or ±0.1% ×1; fault_power_w num 5.42370950516198 ±0.01 or ±0.1% ×1; ground_drop_v num 2.0830188679245287 ±0.01 or ±0.1% ×1; load_power_pct_of_normal num 72.08971164115343 ±0.01 or ±0.1% ×1; load_power_w num 30.50836596653614 ±0.01 or ±0.1% ×1; load_voltage_v num 11.716981132075473 ±0.01 or ±0.1% ×1
- **A08**: motor_terminal_voltage_v num 11.41 ±0.01 or ±0.1% ×2
- **A09**: cal_register int 2560 ×2; shunt_voltage_register_at_4_5a int 18000 ×2
- **A10**: adc_code_at_12v int 3237 ×2; adc_voltage_at_15v num 3.260869565217391 ±0.001 or ±0.1% ×1; input_volts_per_count num 0.0037069597069597075 ±1e-05 or ±0.1% ×1; source_impedance_ohms num 7826.086956521739 ±1.0 or ±0.1% ×1
- **A11**: r_max_ohms num 4720.878083323498 ±1.0 or ±0.1% ×2; rise_time_ns num 995.5775000000002 ±0.5 or ±0.1% ×2
- **A12**: c_for_5ms_nf num 415.2917725412687 ±0.5 or ±0.1% ×2; c_selected_nf num 470 ±0.01 or ±0.1% ×1
- **A14**: galvanometer_ua num -152.90519877675735 ±0.002 or ±0.1% ×2; r4_for_balance_ohms num 3300.0 ±0.002 or ±0.1% ×2; thevenin_ohms num 1770.8333333333333 ±0.002 or ±0.1% ×2; thevenin_v num -0.3472222222222223 ±0.002 or ±0.1% ×2; va_open_v num 6.875 ±0.002 or ±0.1% ×2; va_v num 6.980122324159022 ±0.002 or ±0.1% ×2; … +2 more
- **A15**: g2.error_pct num 0.04001600640256066 ±0.002 or ±0.1% ×2; g2.gain num 3.142857142857143 ±0.0005 or ±0.1% ×2; g2.rf_ohms num 12000 ±0.5 or ±0.1% ×2; g2.rg_ohms num 5600 ±0.5 or ±0.1% ×2; g1.error_pct num -0.36014405762304796 ±0.002 or ±0.1% ×1; g1.gain num 7.323529411764706 ±0.0005 or ±0.1% ×1; … +2 more
- **A16**: code_at_80c int 3633 ×2; r_at_80c_ohms num 1270.3202348436205 ±1.0 or ±0.1% ×1; r_ntc_ohms num 5082.8729281767955 ±1.0 or ±0.1% ×1; self_heat_error_c num 0.1815 ±0.001 or ±0.1% ×1; self_heat_power_mw num 0.27225 ±0.001 or ±0.1% ×1; temp_c num 41.04884974563316 ±0.05 or ±0.1% ×1
- **A17**: ccm_boundary_load_a num 0.4398148148148148 ±0.002 or ±0.1% ×2; l_min_uh num 14.660493827160494 ±0.01 or ±0.1% ×2; min_load_mode enum 'DCM' ×2; output_ripple_mv num 21.057800224466895 ±0.05 or ±0.1% ×2; peak_current_a num 3.439814814814815 ±0.002 or ±0.1% ×2; ripple_a num 0.8796296296296297 ±0.002 or ±0.1% ×2; … +1 more
- **B01**: v_0c num 3.954659949622166 ±0.005 or ±0.1% ×2; v_20c num 2.928452579034942 ±0.005 or ±0.1% ×2; v_90c num 0.44123031856462835 ±0.005 or ±0.1% ×2; open_circuit_dtc enum 'P0118' ×1; short_to_ground_dtc enum 'P0117' ×1
- **B04**: motor_voltage_v num 8.75 ±0.01 or ±0.1% ×1
- **B09**: engine_speed_rpm num 3332.5 ±0.01 or ±0.1% ×2; throttle_pct num 63.2 ±0.01 or ±0.1% ×2; torque_nm num -810.5 ±0.01 or ±0.1% ×2; checksum_valid bool False ×1; coolant_temp_c num 46 ±0.01 or ±0.1% ×1; gear num 14 ±0.01 or ±0.1% ×1
- **B10**: injector_duty_pct num 7.832322118036404 ±0.05 or ±0.1% ×2; injector_pulse_width_ms num 3.7595146166574738 ±0.005 or ±0.1% ×2; air_density_kg_m3 num 0.6895029468063129 ±0.0005 or ±0.1% ×1; theoretical_airflow_gps num 28.729289450263032 ±0.01 or ±0.1% ×1; volumetric_efficiency_pct num 49.42690986 ±0.05 or ±0.1% ×1
- **C09**: forbidden_pair_rejected_no_writes ×1; write_failure_triggers_failsafe ×1
- **C11**: fmt_hours ×1
- **C14**: multi_frame ×2
- **D07**: ambiguous_time_uses_first_occurrence ×2; fall_back_is_longer ×2; multi_day_counts_days ×2; spring_forward_is_shorter ×2
- **E01**: difference_pp num 26.53319609081788 ±0.03 ×1; simple_avg_gp_pct num 49.48887658455856 ±0.02 ×1
- **E06**: additional_product_gp_needed num 2319.9999999999927 ±0.01 ×2; required_product_gp_pct num 42.833333333333314 ±0.01 ×2
- **E07**: avg_cogs num 2039.6009615384617 ±0.01 ×2; avg_ending_value num 330.39903846153857 ±0.01 ×2; avg_final_unit_cost num 13.215961538461542 ±0.0001 ×2; cogs_difference num 10.399038461538339 ±0.01 ×2; fifo_cogs num 2050.0 ±0.01 ×1; fifo_ending_value num 320.0 ±0.01 ×1
- **E08**: gp_pct num 37.37 ±0.01 ×2; total_cost num 1144.14 ±0.01 ×2; total_retail num 1826.83 ±0.01 ×2
- **F02**: exactly three bullet lines starting '- ' ×1
- **F03**: contains 'falling' ×2
- **F05**: row 2 == BRK-1042,2,73.58,49.1 ×2; row 3 == AAA-0001,3,69.66,55.3 ×2; row 5 == FLT-0007,6,44.04,63.9 ×2; row 6 == PMP-2201,1,1.50,1.5 ×2
- **F06**: fully valid schedule with makespan <= 6 (optimal) ×2
- **F07**: first letters spell FUSES ×2; sentence 3 has exactly 9 words ×2; sentence 4 has exactly 10 words ×2; sentence 5 has exactly 11 words ×2
- **G04**: adjusted_laps.51 num 405 ±0.001 ×2; adjusted_laps.7 num 409 ±0.001 ×2; classification list ['7', '12', '23', '51'] ×2; disqualified set ['88'] ×2; penalty_laps.51 num 9 ±0.001 ×2; penalty_laps.7 num 3 ±0.001 ×2; … +1 more
- **G05**: cars.22.penalty_s num 20 ±0.001 ×2; cars.8.penalty_s num 15 ±0.001 ×2; classification list ['14', '3', '8', '60', '22'] ×2
- **G06**: answers[q=Q5].source null None ×2; answers[q=Q5].status enum 'CONFLICT' ×2; answers[q=Q5].value null None ×2; answers[q=Q6].source enum 'TSB-31' ×2; answers[q=Q6].status enum 'ANSWER' ×2; answers[q=Q6].value num 0.04 ±0.0005 ×2
