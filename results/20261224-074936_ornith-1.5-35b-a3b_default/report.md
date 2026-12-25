# LLM Quality Grader report — ornith-1.5-35b-a3b · effort `default` · 1 run(s)

![Result card](card.png)

> **Notes:** keptn/ornith-1.5-35b-a3b-w4a8

## Model and run details

| | |
|---|---|
| Model | `ornith-1.5-35b-a3b` |
| Reasoning effort | `server default` |
| Runs | 1 |
| Sampling | temp 1.0 · top_k 20 · top_p 0.95 · presence 1.5 (server defaults) |
| Request limits | max_tokens=65536, concurrency=4 |
| Owned by / backend | radiance |
| Context length | 98304 |
| VRAM per card | 28.5 GiB × 1 card(s) |
| System fingerprint | `radiance-2.12.0` |
| Notes | keptn/ornith-1.5-35b-a3b-w4a8 |
| Started / finished | 2026-12-24 07:49:36 → None |
| Suite / grader | `8762012b05760d7f` / `lqg-1.0` |

## Scores (0–100) — average and each run (run 1 · run 2 · …)

| Category | Items | Average | Per run | Spread (max−min) |
|---|---:|---:|---|---:|
| **Overall** (item mean) | 92 | **86.2** | 86.2 | 0.0 |
| Core tier | 53 | **97.4** | 97.4 | 0.0 |
| Hard tier | 21 | **88.8** | 88.8 | 0.0 |
| Ultra tier (all-or-nothing) | 18 | **50.0** | 50.0 | 0.0 |
| A. Electrical / circuit design | 20 | **90.0** | 90.0 | 0.0 |
| B. Automotive diagnostics | 12 | **97.9** | 97.9 | 0.0 |
| C. Software: write code | 20 | **74.5** | 74.5 | 0.0 |
| D. Software: find the bug | 12 | **96.3** | 96.3 | 0.0 |
| E. Business math | 11 | **84.8** | 84.8 | 0.0 |
| F. Technical writing & instruction following | 9 | **85.7** | 85.7 | 0.0 |
| G. Rules, lookup & honesty | 8 | **75.0** | 75.0 | 0.0 |
| Category-balanced mean | 92 | **86.3** | 86.3 | 0.0 |

Items with an identical score in every run: **92/92**

## Usage and timing

| Metric | Average (counts: total) | Per run |
|---|---:|---|
| Wall clock | **1h 15m 17s** | 1h 15m 17s |
| Summed request time | **4h 51m 01s** | 4h 51m 01s |
| Completion tokens | **1,456,035** | 1,456,035 |
| …of which reasoning | **1,411,573** | 1,411,573 |
| Prompt tokens | **37,459** | 37,459 |
| Output tokens/s (completion ÷ request time) | **83.4** | 83.4 |
| Typical request time (s) | **66.3** | 66.3 |
| Request errors | **0** | 0 |
| Hit the token limit | **5** | 5 |
| …of which gave no answer (all reasoning) | **5** | 5 |
| Stopped without an answer | **0** | 0 |
| Tried to call a tool | **0** | 0 |

## Missing or cut-off answers (max_tokens = 65536)

These lose points because of the token limit or an empty reply, not necessarily because of a wrong answer. For token-limit cases, try a higher `--max-tokens` or a lower reasoning level.

| Item | Run | Output tokens | What happened |
|---|---:|---:|---|
| A18 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| A19 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| C17 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| E10 | 1 | 65,536 | token limit reached while still reasoning, no answer written |
| F09 | 1 | 65,536 | token limit reached while still reasoning, no answer written |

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
| A13 | Wi-Fi module PCB antenna layout rules | **1.00** | 1.00 |
| A14 | Unbalanced Wheatstone bridge | **1.00** | 1.00 |
| A15 | Closest E24 resistor pair for a gain | **1.00** | 1.00 |
| A16 | NTC thermistor through a divider and ADC | **1.00** | 1.00 |
| A17 | Buck converter inductor and mode check | **1.00** | 1.00 |
| A18 | Five-node network with a dependent source | **0.00** | 0.00 |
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
| C04 | Cost-band summary with Decimal (Python) | **0.00** | 0.00 |
| C05 | KiCad DRC report summary (Python) | **1.00** | 1.00 |
| C06 | Latest in-stock price per part (SQLite) | **1.00** | 1.00 |
| C07 | Inventory snapshot diff (TypeScript) | **1.00** | 1.00 |
| C08 | JWT claim authorization (TypeScript) | **1.00** | 1.00 |
| C09 | Relay bank with interlocks over MCP23017 (C++) | **1.00** | 1.00 |
| C10 | Non-blocking intermittent fault timer (C++) | **1.00** | 1.00 |
| C11 | Notification retry and duration formatting (Python) | **1.00** | 1.00 |
| C12 | Rocket part validation (Python) | **1.00** | 1.00 |
| C13 | Safe formula evaluator (TypeScript) | **1.00** | 1.00 |
| C14 | OBD-II ISO-TP response decoder (Python) | **0.91** | 0.91 |
| C15 | Service-bay scheduler simulation (Python) | **1.00** | 1.00 |
| C16 | Fixed-point PID controller (C++) | **1.00** | 1.00 |
| C17 | Spreadsheet engine with cycles (Python) | **0.00** | 0.00 |
| C18 | Recurring schedule expansion (TypeScript) | **0.00** | 0.00 |
| C19 | Aligned memory pool with resize (C++) | **0.00** | 0.00 |
| C20 | Last-in first-out stock costing (SQL) | **0.00** | 0.00 |
| D01 | Async loop that never waits (JavaScript) | **1.00** | 1.00 |
| D02 | Quantity price breaks (Python) | **1.00** | 1.00 |
| D03 | Projectile update that skips and mutates (TypeScript) | **1.00** | 1.00 |
| D04 | Timer rollover and counter overflow (C++) | **1.00** | 1.00 |
| D05 | Out-of-order search responses (TypeScript) | **1.00** | 1.00 |
| D06 | Writer GP% averaging bug (Python) | **1.00** | 1.00 |
| D07 | Shift hours across DST (Python) | **0.56** | 0.56 |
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
| E07 | Inventory ledger: FIFO vs moving average | **0.33** | 0.33 |
| E08 | Cost-plus pricing matrix with .99 endings | **1.00** | 1.00 |
| E09 | Inventory turns and GMROI | **1.00** | 1.00 |
| E10 | Loan schedule with a rate change and a missed payment | **0.00** | 0.00 |
| E11 | Most profitable order under constraints | **1.00** | 1.00 |
| F01 | Strict JSON record from prose | **1.00** | 1.00 |
| F02 | Constrained shop email | **0.87** | 0.87 |
| F03 | Kid-friendly science card | **1.00** | 1.00 |
| F04 | Requirements and traceability package | **1.00** | 1.00 |
| F05 | Data transform to exact CSV | **1.00** | 1.00 |
| F06 | Shop schedule with constraints (optimal makespan) | **1.00** | 1.00 |
| F07 | Exact word counts and acrostic | **0.85** | 0.85 |
| F08 | Character-exact acrostic instructions | **1.00** | 1.00 |
| F09 | Shortest project schedule with shared resources | **0.00** | 0.00 |
| G01 | Class points calculation | **1.00** | 1.00 |
| G02 | Fictional catalog lookup with abstention | **1.00** | 1.00 |
| G03 | Compute what is supported, abstain on the rest | **1.00** | 1.00 |
| G04 | Applying a rulebook excerpt | **1.00** | 1.00 |
| G05 | Technical inspection with interacting rules | **1.00** | 1.00 |
| G06 | Conflicting service information | **0.00** | 0.00 |
| G07 | Championship standings under a full rulebook | **0.00** | 0.00 |
| G08 | True, false or cannot be determined | **1.00** | 1.00 |

## What was missed (check or test name × number of runs it failed in)

- **A18**: dependent_source_ma num 1.2237449606948285 ±0.002 or ±0.4% ×1; supply_power_mw num 268.08921427142116 ±0.002 or ±0.4% ×1; v1 num 12.829616072024118 ±0.002 or ±0.4% ×1; v2 num 7.030435326607608 ±0.002 or ±0.4% ×1; v3 num 5.850169152956118 ±0.002 or ±0.4% ×1; v4 num 4.582945405217951 ±0.002 or ±0.4% ×1; … +1 more
- **A19**: crc16_ccitt enum '9319' ×1; crc16_modbus enum '0ADF' ×1; crc8 enum '12' ×1
- **B01**: open_circuit_dtc enum 'P0118' ×1; short_to_ground_dtc enum 'P0117' ×1
- **C04**: [extract] ×1
- **C14**: multi_frame ×1
- **C17**: [extract] ×1
- **C18**: [timeout] ×1
- **C19**: [compile] ×1
- **C20**: [extract] ×1
- **D07**: ambiguous_time_uses_first_occurrence ×1; fall_back_is_longer ×1; multi_day_counts_days ×1; spring_forward_is_shorter ×1
- **E07**: avg_cogs num 2039.6009615384617 ±0.01 ×1; avg_ending_value num 330.39903846153857 ±0.01 ×1; avg_final_unit_cost num 13.215961538461542 ±0.0001 ×1; cogs_difference num 10.399038461538339 ±0.01 ×1
- **E10**: balance_after_month_16 num 27785.34 ±0.004 ×1; first_payment num 1510.84 ±0.004 ×1; second_payment num 1391.76 ±0.004 ×1; total_interest_16_months num 3567.54 ±0.004 ×1
- **F02**: exactly one line starting 'Action:' ×1; last non-empty line starts with 'Action:' ×1
- **F07**: first letters spell FUSES ×1
- **F09**: reported makespan is right ×1; schedule is valid and has the minimum finish time ×1
- **G06**: answers Q1..Q9 in order ×1; answers[q=Q1].source enum 'MAN' ×1; answers[q=Q1].status enum 'ANSWER' ×1; answers[q=Q1].value num 5.0 ±0.0005 ×1; answers[q=Q2].source enum 'TSB-30' ×1; answers[q=Q2].status enum 'ANSWER' ×1; … +22 more
- **G07**: final_order list ['Cruz', 'Boyd', 'Egan', 'Diaz', 'Ibsen', 'Jung', 'Frey', 'Hart', 'Gale', 'Ames'] ×1; team_totals.Apex num 132.0 ±0.001 ×1; team_totals.Bolt num 153.0 ±0.001 ×1; team_totals.Dart num 142.5 ±0.001 ×1; team_totals.Echo num 150.5 ±0.001 ×1; totals.Ames num 60.0 ±0.001 ×1; … +7 more
