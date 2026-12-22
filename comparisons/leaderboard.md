# LLM Quality Grader leaderboard

![Leaderboard](leaderboard.png)

Generated 2026-12-22 11:05. One row per model configuration. Scores, output tokens (reasoning included) and time are averages over all runs.

> **Warning:** Results used different concurrency, so times are not directly comparable.

| Rank | Model | Effort | Score | Each run | Core | Hard | Ultra | Output tokens | Time | Runs | Items | Concurrency | Errors | Hit token limit | Notes |
|---:|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | claude-opus-5-5 (Claude Code) | default | **99.5** | 99.7 · 98.9 · 100.0 | 99.8 | 100.0 | 98.1 | 121,850 | 5m 16s | 3 (2 sessions) | 92 | 4 | 0 | 0 |  |
| 2 | claude-sonnet-5-5 (Claude Code) | default | **96.3** | 96.6 · 95.5 · 96.7 | 100.0 | 99.5 | 81.5 | 116,582 | 4m 11s | 3 | 92 | 4 | 0 | 0 |  |
| 3 | claude-haiku-5-5 (Claude Code) | default | **95.8** | 93.7 · 97.4 · 96.3 | 99.2 | 99.5 | 81.5 | 399,764 | 9m 46s | 3 | 92 | 4 | 0 | 1 |  |
| 4 | nemochonk-ultra | default | **94.6** | 94.6 · 94.6 · 94.6 | 100.0 | 95.2 | 77.8 | 941,510 | 4h 01m 25s | 3 | 92 | 4 | 0 | 3 | mistral 5 nemochonk ultra on strata |
| 5 | qwen4-35b-a3b | default | **89.7** | 91.4 · 88.1 · 89.8 | 99.3 | 95.0 | 55.6 | 819,963 | 22m 15s | 3 | 92 | 4 | 0 | 10 | davetha IQ4R radiance image on Brilliance 0.4.1 |
| 6 | muse-glimmer-1.5 | default | **89.5** | 90.1 · 88.9 · 89.6 | 98.7 | 98.9 | 51.9 | 483,880 | 29m 00s | 3 | 92 | 8 | 0 | 25 | keptn ktq v1 m500 tp1 image |
| 7 | ornith-1.5-35b-a3b | default | **76.7** | 76.3 · 78.3 · 75.6 | 94.5 | 81.8 | 18.5 | 1,696,739 | 49m 07s | 3 | 92 | 8 | 0 | 45 | keptn/ornith-1.5-35b-a3b-w4a8 |
| 8 | inkling2-mini | default | **76.0** | 73.7 · 78.6 · 75.6 | 90.3 | 77.8 | 31.5 | 1,612,561 | 56m 48s | 3 | 92 | 4 | 0 | 62 | StillDeadcode/inkling-2-mini-iq4r-v4 |
| 9 | qwen4-35b-a3b | none | **67.7** | 66.4 · 70.6 · 66.2 | 91.7 | 62.2 | 3.7 | 111,005 | 3m 09s | 3 | 92 | 4 | 0 | 1 | davetha IQ4R radiance model on Brilliance 0.4.1 |

## Score by category

Average over all runs, 0–100. **Bold** = best in the category.

| Rank | Model | Effort | A. Electrical / circuit design | B. Automotive diagnostics | C. Software: write code | D. Software: find the bug | E. Business math | F. Technical writing & instruction following | G. Rules, lookup & honesty |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | claude-opus-5-5 (Claude Code) | default | **100.0** | **100.0** | **100.0** | **100.0** | **100.0** | **95.4** | **100.0** |
| 2 | claude-sonnet-5-5 (Claude Code) | default | 93.3 | 97.2 | **100.0** | **100.0** | 87.9 | 95.2 | **100.0** |
| 3 | claude-haiku-5-5 (Claude Code) | default | 91.5 | 99.7 | **100.0** | 97.2 | 99.1 | 88.9 | 91.7 |
| 4 | nemochonk-ultra | default | 95.0 | **100.0** | 95.0 | **100.0** | **100.0** | 88.9 | 75.0 |
| 5 | qwen4-35b-a3b | default | 93.1 | 96.5 | 82.9 | 86.9 | 98.0 | 84.6 | 86.8 |
| 6 | muse-glimmer-1.5 | default | 81.5 | **100.0** | 91.2 | 96.0 | 81.8 | 85.2 | 95.8 |
| 7 | ornith-1.5-35b-a3b | default | 80.0 | 86.8 | 66.3 | 69.4 | 85.4 | 79.8 | 75.0 |
| 8 | inkling2-mini | default | 82.9 | 94.4 | 51.7 | 72.2 | 78.8 | 77.8 | 91.2 |
| 9 | qwen4-35b-a3b | none | 60.6 | 66.8 | 76.5 | 74.1 | 66.5 | 65.5 | 59.6 |
