# LLM Quality Grader leaderboard

![Leaderboard](leaderboard.png)

Generated 2026-12-21 15:21. One row per model configuration. Scores, output tokens (reasoning included) and time are averages over all runs.

> **Warning:** Results used different concurrency, so times are not directly comparable.

| Rank | Model | Effort | Score | Each run | Core | Hard | Ultra | Output tokens | Time | Runs | Items | Concurrency | Errors | Hit token limit | Notes |
|---:|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | claude-sonnet-5-5 (Claude Code) | default | **96.2** | 96.6 · 95.2 · 96.7 | 100.0 | 99.2 | 81.5 | 116,582 | 4m 11s | 3 | 92 | 4 | 0 | 0 |  |
| 2 | claude-haiku-5-5 (Claude Code) | default | **95.7** | 93.5 · 97.2 · 96.3 | 99.0 | 99.5 | 81.5 | 399,861 | 9m 46s | 3 | 92 | 4 | 0 | 1 |  |
| 3 | qwen4-35b-a3b | default | **89.7** | 91.4 · 88.1 · 89.6 | 99.2 | 95.0 | 55.6 | 821,078 | 22m 15s | 3 | 92 | 4 | 0 | 10 | davetha IQ4R radiance image on Brilliance 0.4.1 |
| 4 | muse-glimmer-1.5 | default | **89.5** | 90.1 · 88.9 · 89.6 | 98.7 | 98.9 | 51.9 | 484,016 | 29m 00s | 3 | 92 | 8 | 0 | 25 | keptn ktq v1 m500 tp1 image |
| 5 | qwen4-35b-a3b | none | **67.7** | 66.4 · 70.6 · 66.2 | 91.7 | 62.2 | 3.7 | 111,010 | 3m 09s | 3 | 92 | 4 | 0 | 1 | davetha IQ4R radiance model on Brilliance 0.4.1 |

## Score by category

Average over all runs, 0–100. **Bold** = best in the category.

| Rank | Model | Effort | A. Electrical / circuit design | B. Automotive diagnostics | C. Software: write code | D. Software: find the bug | E. Business math | F. Technical writing & instruction following | G. Rules, lookup & honesty |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | claude-sonnet-5-5 (Claude Code) | default | 93.0 | 97.2 | **100.0** | **100.0** | 87.9 | **95.2** | **100.0** |
| 2 | claude-haiku-5-5 (Claude Code) | default | 91.5 | 98.6 | **100.0** | 97.2 | **99.1** | 88.9 | 91.7 |
| 3 | qwen4-35b-a3b | default | **93.1** | 96.0 | 82.9 | 86.9 | 98.0 | 84.6 | 86.8 |
| 4 | muse-glimmer-1.5 | default | 81.5 | **100.0** | 91.2 | 96.0 | 81.8 | 85.2 | 95.8 |
| 5 | qwen4-35b-a3b | none | 60.6 | 66.8 | 76.5 | 74.1 | 66.5 | 65.5 | 59.6 |
