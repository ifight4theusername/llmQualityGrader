# LLM Quality Grader report — gemma4-31b · effort `default` · 3 run(s)

![Result card](card.png)

> **Notes:** keptn/gemma4-31b-heretic-ara-a4 thinking on

## Model and run details

| | |
|---|---|
| Model | `gemma4-31b` |
| Reasoning effort | `server default` |
| Runs | 3 |
| Sampling | temp 1.0 · top_k 64 · top_p 0.95 (server defaults) |
| Request limits | max_tokens=65536, concurrency=4 |
| Owned by / backend | radiance |
| Context length | 65536 |
| VRAM per card | 29.0 GiB × 1 card(s) |
| System fingerprint | `radiance-2.12.0` |
| Notes | keptn/gemma4-31b-heretic-ara-a4 thinking on |
| Started / finished | 2026-12-23 14:44:55 → 2026-12-23 16:26:22 |
| Suite / grader | `8762012b05760d7f` / `lqg-1.0` |

## Scores (0–100) — average and each run (run 1 · run 2 · …)

| Category | Items | Average | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 92 | **84.5** | 83.6 · 84.1 · 85.7 | 2.1 |
| Core tier | 53 | **96.9** | 97.1 · 96.5 · 97.2 | 0.7 |
| Hard tier | 21 | **96.7** | 97.2 · 96.3 · 96.7 | 0.9 |
| Ultra tier (all-or-nothing) | 18 | **33.3** | 27.8 · 33.3 · 38.9 | 11.1 |
| A. Electrical / circuit design | 20 | **92.3** | 93.1 · 90.7 · 93.1 | 2.4 |
| B. Automotive diagnostics | 12 | **99.0** | 100.0 · 99.0 · 97.9 | 2.1 |
| C. Software: write code | 20 | **78.2** | 75.0 · 79.5 · 80.0 | 5.0 |
| D. Software: find the bug | 12 | **79.6** | 79.6 · 79.6 · 79.6 | 0.0 |
| E. Business math | 11 | **83.7** | 80.1 · 80.9 · 90.0 | 9.9 |
| F. Technical writing & instruction following | 9 | **77.8** | 77.8 · 77.8 · 77.8 | 0.0 |
| G. Rules, lookup & honesty | 8 | **74.5** | 73.6 · 75.0 · 75.0 | 1.4 |
| Category-balanced mean | 92 | **83.6** | 82.7 · 83.2 · 84.8 | 2.0 |

Items with an identical score in every run: **82/92**

## Usage and timing

| Metric | Average (counts: total) | Per run |
|---|---:|---|
| Wall clock | **33m 49s** | 34m 24s · 34m 55s · 32m 08s |
| Summed request time | **2h 08m 12s** | 2h 09m 21s · 2h 11m 37s · 2h 03m 38s |
| Completion tokens | **431,366** | 432,119 · 443,546 · 418,434 |
| …of which reasoning | **391,357** | 390,041 · 406,495 · 377,534 |
| Prompt tokens | **38,980** | 38,980 · 38,980 · 38,980 |
| Output tokens/s (completion ÷ request time) | **56.1** | 55.7 · 56.2 · 56.4 |
| Typical request time (s) | **52.2** | 53.8 · 52.6 · 50.3 |
| Request errors | **0** | 0 · 0 · 0 |
| Hit the token limit | **0** | 0 · 0 · 0 |
| …of which gave no answer (all reasoning) | **0** | 0 · 0 · 0 |
| Stopped without an answer | **0** | 0 · 0 · 0 |
| Tried to call a tool | **0** | 0 · 0 · 0 |

## Items (score 0–1)

| ID | Title | Average | Per run |
|---|---|---:|---|
| A01 | TVS selection against a 60 V converter | **1.00** | 1.00 · 1.00 · 1.00 |
| A02 | P-channel MOSFET reverse-battery protection | **0.62** | 0.62 · 0.62 · 0.62 |
| A03 | LDO dissipation and junction temperature | **1.00** | 1.00 · 1.00 · 1.00 |
| A04 | NPN relay driver base resistor | **1.00** | 1.00 · 1.00 · 1.00 |
| A05 | Analog switch resistance in a resistance-measurement path | **1.00** | 1.00 · 1.00 · 1.00 |
| A06 | Digital potentiometer as a rheostat | **1.00** | 1.00 · 1.00 · 1.00 |
| A07 | High-resistance ground fault | **1.00** | 1.00 · 1.00 · 1.00 |
| A08 | Voltage-drop survey of a motor circuit | **1.00** | 1.00 · 1.00 · 1.00 |
| A09 | INA226 calibration | **1.00** | 1.00 · 1.00 · 1.00 |
| A10 | Voltage divider into a 12-bit ADC | **0.95** | 1.00 · 0.86 · 1.00 |
| A11 | I2C pull-up resistor window | **1.00** | 1.00 · 1.00 · 1.00 |
| A12 | RC debounce timing | **1.00** | 1.00 · 1.00 · 1.00 |
| A13 | Wi-Fi module PCB antenna layout rules | **1.00** | 1.00 · 1.00 · 1.00 |
| A14 | Unbalanced Wheatstone bridge | **1.00** | 1.00 · 1.00 · 1.00 |
| A15 | Closest E24 resistor pair for a gain | **1.00** | 1.00 · 1.00 · 1.00 |
| A16 | NTC thermistor through a divider and ADC | **0.89** | 1.00 · 0.67 · 1.00 |
| A17 | Buck converter inductor and mode check | **1.00** | 1.00 · 1.00 · 1.00 |
| A18 | Five-node network with a dependent source | **1.00** | 1.00 · 1.00 · 1.00 |
| A19 | Three CRCs over one frame | **0.00** | 0.00 · 0.00 · 0.00 |
| A20 | Oscillator with a switched charge path and a supply step | **1.00** | 1.00 · 1.00 · 1.00 |
| B01 | ECT sensor voltage divider and circuit codes | **0.96** | 1.00 · 0.88 · 1.00 |
| B02 | Shared 5 V reference pulled down | **1.00** | 1.00 · 1.00 · 1.00 |
| B03 | Parasitic-draw procedure ordering | **1.00** | 1.00 · 1.00 · 1.00 |
| B04 | High-resistance cooling-fan feed | **1.00** | 1.00 · 1.00 · 1.00 |
| B05 | Backfeed with the fuse removed | **1.00** | 1.00 · 1.00 · 1.00 |
| B06 | Fuel-trim interpretation | **1.00** | 1.00 · 1.00 · 1.00 |
| B07 | CAN bus termination and levels | **1.00** | 1.00 · 1.00 · 1.00 |
| B08 | Single-fault isolation from a wiring description | **1.00** | 1.00 · 1.00 · 1.00 |
| B09 | Decode CAN signals (Intel and Motorola byte order) | **0.92** | 1.00 · 1.00 · 0.75 |
| B10 | MAF plausibility and injector pulse width | **1.00** | 1.00 · 1.00 · 1.00 |
| B11 | Ravigneaux gearset ratios and element speeds | **1.00** | 1.00 · 1.00 · 1.00 |
| B12 | Three simultaneous faults from voltage readings | **1.00** | 1.00 · 1.00 · 1.00 |
| C01 | Projectile launch angles (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C02 | Color utilities (TypeScript) | **0.00** | 0.00 · 0.00 · 0.00 |
| C03 | Destructible terrain crater (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C04 | Cost-band summary with Decimal (Python) | **0.97** | 1.00 · 0.90 · 1.00 |
| C05 | KiCad DRC report summary (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C06 | Latest in-stock price per part (SQLite) | **1.00** | 1.00 · 1.00 · 1.00 |
| C07 | Inventory snapshot diff (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C08 | JWT claim authorization (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C09 | Relay bank with interlocks over MCP23017 (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C10 | Non-blocking intermittent fault timer (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C11 | Notification retry and duration formatting (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C12 | Rocket part validation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C13 | Safe formula evaluator (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C15 | Service-bay scheduler simulation (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| C16 | Fixed-point PID controller (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| C17 | Spreadsheet engine with cycles (Python) | **0.00** | 0.00 · 0.00 · 0.00 |
| C18 | Recurring schedule expansion (TypeScript) | **0.00** | 0.00 · 0.00 · 0.00 |
| C19 | Aligned memory pool with resize (C++) | **0.67** | 0.00 · 1.00 · 1.00 |
| C20 | Last-in first-out stock costing (SQL) | **0.00** | 0.00 · 0.00 · 0.00 |
| D01 | Async loop that never waits (JavaScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D02 | Quantity price breaks (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D04 | Timer rollover and counter overflow (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D05 | Out-of-order search responses (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D06 | Writer GP% averaging bug (Python) | **1.00** | 1.00 · 1.00 · 1.00 |
| D07 | Shift hours across DST (Python) | **0.56** | 0.56 · 0.56 · 0.56 |
| D08 | Splitting a payment by weight (TypeScript) | **1.00** | 1.00 · 1.00 · 1.00 |
| D09 | Moving-average filter (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| D10 | Async cache with races (TypeScript) | **0.00** | 0.00 · 0.00 · 0.00 |
| D11 | Streaming CSV parser (Python) | **0.00** | 0.00 · 0.00 · 0.00 |
| D12 | Serial packet decoder that loses sync (C++) | **1.00** | 1.00 · 1.00 · 1.00 |
| E01 | Simple vs. revenue-weighted GP% | **1.00** | 1.00 · 1.00 · 1.00 |
| E02 | Cost-band contribution and shortfall | **0.92** | 0.95 · 0.90 · 0.90 |
| E03 | Margin vs. markup | **1.00** | 1.00 · 1.00 · 1.00 |
| E04 | Pricing through a customer discount | **1.00** | 1.00 · 1.00 · 1.00 |
| E05 | Billing efficiency and labor GP | **1.00** | 1.00 · 1.00 · 1.00 |
| E06 | Blended GP target | **1.00** | 1.00 · 1.00 · 1.00 |
| E07 | Inventory ledger: FIFO vs moving average | **1.00** | 1.00 · 1.00 · 1.00 |
| E08 | Cost-plus pricing matrix with .99 endings | **1.00** | 1.00 · 1.00 · 1.00 |
| E09 | Inventory turns and GMROI | **0.95** | 0.86 · 1.00 · 1.00 |
| E10 | Loan schedule with a rate change and a missed payment | **0.00** | 0.00 · 0.00 · 0.00 |
| E11 | Most profitable order under constraints | **0.33** | 0.00 · 0.00 · 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 · 1.00 · 1.00 |
| F02 | Constrained shop email | **1.00** | 1.00 · 1.00 · 1.00 |
| F03 | Kid-friendly science card | **1.00** | 1.00 · 1.00 · 1.00 |
| F04 | Requirements and traceability package | **1.00** | 1.00 · 1.00 · 1.00 |
| F05 | Data transform to exact CSV | **1.00** | 1.00 · 1.00 · 1.00 |
| F06 | Shop schedule with constraints (optimal makespan) | **1.00** | 1.00 · 1.00 · 1.00 |
| F07 | Exact word counts and acrostic | **1.00** | 1.00 · 1.00 · 1.00 |
| F08 | Character-exact acrostic instructions | **0.00** | 0.00 · 0.00 · 0.00 |
| F09 | Shortest project schedule with shared resources | **0.00** | 0.00 · 0.00 · 0.00 |
| G01 | Class points calculation | **1.00** | 1.00 · 1.00 · 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 · 1.00 · 1.00 |
| G03 | Compute what is supported, abstain on the rest | **0.96** | 0.89 · 1.00 · 1.00 |
| G04 | Applying a rulebook excerpt | **1.00** | 1.00 · 1.00 · 1.00 |
| G05 | Technical inspection with interacting rules | **1.00** | 1.00 · 1.00 · 1.00 |
| G06 | Conflicting service information | **1.00** | 1.00 · 1.00 · 1.00 |
| G07 | Championship standings under a full rulebook | **0.00** | 0.00 · 0.00 · 0.00 |
| G08 | True, false or cannot be determined | **0.00** | 0.00 · 0.00 · 0.00 |

## What was missed (check or test name × number of runs it failed in)

- **A02**: battery_positive_to enum 'DRAIN' ×3; body_diode_anode enum 'DRAIN' ×3; load_to enum 'SOURCE' ×3
- **A10**: adc_code_at_12v int 3237 ×1
- **A16**: r_ntc_ohms num 5082.8729281767955 ±1.0 or ±0.1% ×1; temp_c num 41.04884974563316 ±0.05 or ±0.1% ×1
- **A19**: crc16_ccitt enum '9319' ×3; crc16_modbus enum '0ADF' ×3; crc8 enum '12' ×1
- **B01**: v_0c num 3.954659949622166 ±0.005 or ±0.1% ×1
- **B09**: torque_nm num -810.5 ±0.01 or ±0.1% ×1
- **C02**: mixHex RangeError t ×3; mixHex TypeError color ×3; mixHex channel math ×3; mixHex endpoints ×3; mixHex half rounds .5 up ×3; mixHex shorthand + lowercase output ×3; … +6 more
- **C04**: band_accepts_decimal_and_int ×1
- **C17**: cycle_through_untaken_branch_and_range ×2; functions_ignore_non_numbers_in_ranges ×2; iferror_cannot_rescue_a_member_but_can_rescue_a_dependent ×2; lazy_if ×2; long_dependency_chain ×2; overlapping_cycles ×2; … +13 more
- **C18**: [timeout] ×1; interval across years ×1; monthly negative day ×1; same date twice counts once ×1; weekly interval counts Monday weeks ×1
- **C19**: alignment_gap_stays_usable ×1; failed_resize_changes_nothing ×1; many_gaps_stay_fast ×1; random_against_model ×1; resize_keeps_alignment ×1; resize_prefers_staying_put ×1; … +2 more
- **C20**: random_against_simulation ×3; unknown_sku_and_no_receipts ×3; newer_stock_covers_older_layers ×2; newest_layer_first ×2; no_sales ×2; order_is_day_then_id ×2; … +3 more
- **D07**: ambiguous_time_uses_first_occurrence ×3; fall_back_is_longer ×3; multi_day_counts_days ×3; spring_forward_is_shorter ×3
- **D10**: background refresh that throws synchronously ×3; invalidate during a background refresh ×3; old load finishing first does not disturb the new one ×3; synchronous throw becomes a rejection ×2; a hit does not extend the lifetime ×1; age starts when the load finishes ×1; … +14 more
- **D11**: crlf_and_lone_cr ×2; escaped_quotes ×2; blank_lines_versus_empty_fields ×1; byte_order_mark_only_at_the_start ×1; quote_inside_plain_field_is_literal ×1; quoted_delimiters_and_newlines ×1; … +1 more
- **E02**: bands[band=B1].gp_pct num 54.91776583618303 ±0.01 ×2; bands[band=B4].shortfall num 983.3700000000003 ±0.01 ×2; bands[band=B4].gp_pct num 30.922898534127345 ±0.01 ×1
- **E09**: dead_stock_pct num 12.526006935182716 ±0.01 ×1
- **E10**: balance_after_month_16 num 27785.34 ±0.004 ×3; first_payment num 1510.84 ±0.004 ×3; second_payment num 1391.76 ±0.004 ×3; total_interest_16_months num 3567.54 ±0.004 ×3
- **E11**: goods_cost num 1326.4 ±0.004 ×2; profit num 905.4 ±0.004 ×2; units.P1 int 0 ×2; units.P2 int 10 ×2
- **F08**: every line is exactly 40 characters ×3; every line has exactly 7 words ×2; no word is used twice ×1
- **F09**: schedule is valid and has the minimum finish time ×3; reported makespan is right ×2
- **G03**: parts_gp_pct num 36.0 ±0.01 ×1
- **G07**: final_order list ['Cruz', 'Boyd', 'Egan', 'Diaz', 'Ibsen', 'Jung', 'Frey', 'Hart', 'Gale', 'Ames'] ×2; team_totals.Echo num 150.5 ±0.001 ×2; team_totals.Bolt num 153.0 ±0.001 ×1; totals.Ames num 60.0 ±0.001 ×1; totals.Egan num 76.0 ±0.001 ×1; totals.Gale num 63.0 ±0.001 ×1; … +1 more
- **G08**: answers list ['FALSE', 'UNDETERMINED', 'UNDETERMINED', 'TRUE', 'UNDETERMINED', 'TRUE', 'UNDETERMINED', 'FALSE', 'TRUE', 'UNDETERMINED', 'UNDETERMINED', 'FALSE'] ×3
