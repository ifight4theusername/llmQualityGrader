#!/usr/bin/env python3
"""LLM Quality Grader — deterministic local-LLM eval. No human or LLM judge.

  python3 run.py                     # interactive: asks for URL, port, reasoning level, runs
  python3 run.py run --url llm-box.example.net --port 8000 --effort high --runs 3
  python3 run.py grade results/<dir> # re-grade saved answers (deterministic)
  python3 run.py compare             # pick saved results -> comparison document
  python3 run.py leaderboard         # rank saved results: score, tokens, time
  python3 run.py selftest            # golden answers must score 100 %, wrong ones less
  python3 run.py prompts             # write PROMPTS.md (the full prompt set + grading)

Standard library only. Model-written code runs in a bubblewrap sandbox (no network,
read-only host filesystem).
"""
import argparse
import concurrent.futures as cf
import json
import os
import re
import sys
import threading
import time
import urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from lqg import GRADER_VERSION, client, privacy, report, sandbox, visual  # noqa: E402
from lqg.grade import grade_item, prompt_text  # noqa: E402
from suite import load, suite_hash  # noqa: E402

RESULTS = os.path.join(HERE, "results")
COMMON_EFFORTS = ["none", "minimal", "low", "medium", "high", "xhigh"]


def connect(url, port, a):
    """Probe the server; if it demands a key, ask for one (hidden input). The key is never written to disk."""
    privacy.add_secret(a.api_key)
    for _ in range(3):
        try:
            return client.probe(client.normalize_base_url(url, port), a.api_key)
        except client.AuthRequired as e:
            if not sys.stdin.isatty():
                sys.exit(f"{e}. Pass --api-key or set OPENAI_API_KEY.")
            print(e)
            import getpass
            a.api_key = getpass.getpass("API key (hidden; not saved anywhere): ").strip() or None
            privacy.add_secret(a.api_key)
        except ConnectionError as e:
            sys.exit(str(e))
    sys.exit("giving up after 3 rejected keys")


def ask(q, default=None, validate=None):
    if not sys.stdin.isatty():
        if default is not None:
            return default
        sys.exit(f"missing required input: {q} (pass it as a flag when not running interactively)")
    while True:
        a = input(f"{q}{f' [{default}]' if default not in (None, '') else ''}: ").strip()
        if not a and default is not None:
            a = default
        if validate is None:
            return a
        err = validate(a)
        if err is None:
            return a
        print(f"  {err}")


def toolchain_versions(st):
    """Versions only - never local paths (results are meant to be shared)."""
    import platform
    import subprocess
    gxx = None
    if st.get("g++"):
        try:
            gxx = subprocess.run(["g++", "--version"], capture_output=True, text=True, timeout=10).stdout.splitlines()[0]
        except (OSError, subprocess.TimeoutExpired, IndexError):
            gxx = "unknown"
    return {"python": platform.python_version(), "node": st.get("node_version"), "g++": gxx,
            "sandbox": "bubblewrap" if st.get("bwrap") and not sandbox.UNSAFE_NO_SANDBOX else "NONE"}


def write_json(path, obj, terms):
    with open(path, "w") as f:
        json.dump(privacy.scrub(obj, terms), f, indent=1, sort_keys=path.endswith("scores.json"))


def slug(s):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", s).strip("-")[:60]


# ------------------------------------------------------------------ run
def cmd_run(a):
    if a.unsafe_no_sandbox:
        sandbox.UNSAFE_NO_SANDBOX = True
    try:
        tools = sandbox.require_toolchains()
    except sandbox.ToolchainError as e:
        sys.exit(f"cannot grade code items: {e}")
    items = load()
    if a.only:
        keep = {x.strip().upper() for x in a.only.split(",")}
        items = [i for i in items if i["id"] in keep]

    if a.resume:
        rdir = a.resume
        with open(os.path.join(rdir, "meta.json")) as f:
            meta = json.load(f)
        model, effort, n_runs = meta["model"], meta["effort"], meta["n_runs"]
        base = privacy.load_endpoints().get(meta["label"])
        if not base:
            url = a.url or ask("Model server URL or host for this result (not stored in results/)")
            port = a.port if a.port is not None else ask("Port (blank = from URL / scheme default)", "")
            base, _ = connect(url, port, a)
        else:
            base, _ = connect(base, None, a)
        s = meta["settings"]
        a.max_tokens, a.temperature, a.seed, a.timeout, a.concurrency = (s["max_tokens"], s["temperature"], s["seed"],
                                                                         s["timeout"], s["concurrency"])
        extra = s.get("extra_body")
        if meta.get("only"):
            items = [i for i in items if i["id"] in set(meta["only"])]
        print(f"resuming {rdir}: {model} effort={effort or 'default'} runs={n_runs}")
    else:
        url = a.url or ask("Model server URL or host (e.g. llm-box.example.net or http://127.0.0.1)")
        port = a.port if a.port is not None else ask("Port (blank = from URL / scheme default)", "")
        base, models = connect(url, port, a)
        ids = [m.get("id") for m in models]
        if a.model:
            model = a.model
        elif len(ids) == 1:
            model = ids[0]
        else:
            for n, i in enumerate(ids, 1):
                print(f"  {n}. {i}")
            pick = ask("Model number", "1", lambda x: None if x.isdigit() and 1 <= int(x) <= len(ids) else "pick a listed number")
            model = ids[int(pick) - 1]
        info = next((m for m in models if m.get("id") == model), {})
        efforts = ((info.get("capabilities") or {}).get("reasoning_efforts")) or COMMON_EFFORTS
        choices = ["default"] + list(efforts)
        effort = a.effort or ask(f"Reasoning level ({' / '.join(choices)}; 'default' sends nothing)", "default",
                                 lambda x: None if x in choices else f"choose one of {choices}")
        effort = None if effort == "default" else effort
        n_runs = a.runs or int(ask("Number of runs", "3", lambda x: None if x.isdigit() and int(x) >= 1 else "integer >= 1"))
        if a.concurrency is None:
            a.concurrency = int(ask("Concurrent requests (1 = cleanest timing; higher finishes sooner if the server supports it)", "1",
                                    lambda x: None if x.isdigit() and int(x) >= 1 else "integer >= 1"))
        if a.concurrency < 1:
            sys.exit("--concurrency must be at least 1")
        if a.max_tokens is None:
            a.max_tokens = int(ask("Max output tokens per answer, reasoning included", "32768",
                                   lambda x: None if x.isdigit() and int(x) >= 1 else "integer >= 1"))
        notes = a.notes
        if notes is None:
            notes = ask("Notes shown in the report and image (quantization, GPU, backend, anything; blank = none)", "") or None
        extra = json.loads(a.extra_body) if a.extra_body else None
        stamp = time.strftime("%Y%m%d-%H%M%S")
        rdir = os.path.join(a.out or RESULTS, f"{stamp}_{slug(model)}_{effort or 'default'}")
        os.makedirs(rdir, exist_ok=True)
        privacy.save_endpoint(os.path.basename(rdir), base)
        meta = {"label": os.path.basename(rdir), "model": model, "model_info": info,
                "effort": effort, "n_runs": n_runs, "notes": notes,
                "settings": {"max_tokens": a.max_tokens, "temperature": a.temperature, "seed": a.seed,
                             "timeout": a.timeout, "concurrency": a.concurrency, "extra_body": extra},
                "only": [i["id"] for i in items] if a.only else None,
                "suite_hash": suite_hash(load()), "grader": GRADER_VERSION, "toolchain": toolchain_versions(tools),
                "started": time.strftime("%Y-%m-%d %H:%M:%S"), "run_timing": []}
        write_json(os.path.join(rdir, "meta.json"), meta, privacy.sensitive_terms([base]))
        print(f"\n{len(items)} prompts × {n_runs} run(s) · {model} · effort={effort or 'default'} · {base}\n→ {rdir}\n")

    terms = privacy.sensitive_terms([base])
    resp_path = os.path.join(rdir, "responses.jsonl")
    done = {}
    if os.path.exists(resp_path):
        with open(resp_path) as f:
            for line in f:
                if line.strip():
                    r = json.loads(line)
                    if not r.get("error"):
                        done[(r["run"], r["id"])] = r
    lock = threading.Lock()

    def one(run, it):
        last = None
        for attempt in range(3):
            try:
                res = client.chat(base, model, prompt_text(it), effort=effort, max_tokens=a.max_tokens,
                                  temperature=a.temperature, seed=a.seed, extra_body=extra, api_key=a.api_key,
                                  timeout=a.timeout)
                return {"run": run, "id": it["id"], **res, "error": None}
            except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
                last = f"{type(e).__name__}: {e}"
                time.sleep(3 * (attempt + 1))
        return {"run": run, "id": it["id"], "answer": "", "error": last}

    for run in range(1, n_runs + 1):
        todo = [it for it in items if (run, it["id"]) not in done]
        if not todo:
            continue
        t0 = time.monotonic()
        print(f"── run {run}/{n_runs}: {len(todo)} prompt(s)")
        with cf.ThreadPoolExecutor(a.concurrency) as ex:
            futs = [ex.submit(one, run, it) for it in todo]
            for k, fu in enumerate(cf.as_completed(futs), 1):
                r = fu.result()
                with lock:
                    with open(resp_path, "a") as f:
                        f.write(json.dumps(privacy.scrub(r, terms), ensure_ascii=False) + "\n")
                    if not r.get("error"):
                        done[(run, r["id"])] = r
                st = f"ERROR {r['error']}" if r.get("error") else \
                    f"{r.get('finish_reason')} {r.get('completion_tokens')} tok {r.get('elapsed_s'):.1f}s"
                why = report.limit_status(r)
                print(f"   [{k:2}/{len(todo)}] {r['id']} {st}" + (f"  !! {report.LIMIT_TEXT[why]}" if why else ""), flush=True)
                if r.get("served_model") and not meta.get("served_model"):
                    meta["served_model"], meta["system_fingerprint"] = r.get("served_model"), r.get("system_fingerprint")
        wall = time.monotonic() - t0
        prev = next((t for t in meta["run_timing"] if t["run"] == run), None)
        if prev:
            prev["wall_clock_s"] += wall
            prev["segments"] += 1
        else:
            meta["run_timing"].append({"run": run, "wall_clock_s": wall, "segments": 1})
        write_json(os.path.join(rdir, "meta.json"), meta, terms)

    missing = [(r, i["id"]) for r in range(1, n_runs + 1) for i in items if (r, i["id"]) not in done]
    meta["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    write_json(os.path.join(rdir, "meta.json"), meta, terms)
    if missing:
        print(f"\n{len(missing)} request(s) failed after retries; they score 0. Resume with: python3 run.py run --resume {rdir}")
    if not a.no_grade:
        grade_dir(rdir, a.jobs)


# ------------------------------------------------------------------ grade
def load_responses(rdir):
    best = {}
    with open(os.path.join(rdir, "responses.jsonl")) as f:
        for line in f:
            if line.strip():
                r = json.loads(line)
                k = (r["run"], r["id"])
                if k not in best or not r.get("error"):
                    best[k] = r  # a successful answer beats an error; later successes win
    return sorted(best.values(), key=lambda r: (r["run"], r["id"]))


def grade_dir(rdir, jobs=None):
    sandbox.require_toolchains()
    with open(os.path.join(rdir, "meta.json")) as f:
        meta = json.load(f)
    items = {i["id"]: i for i in load()}
    if meta.get("only"):
        items = {k: v for k, v in items.items() if k in set(meta["only"])}
    if meta.get("suite_hash") != suite_hash(load()):
        print(f"note: answers were collected with suite {meta.get('suite_hash')}, grading with {suite_hash(load())}")
    responses = load_responses(rdir)
    asked = {r["id"] for r in responses}
    if not meta.get("only") and asked and not asked >= set(items):
        print(f"note: grading the {len(asked & set(items))} items that were asked (the suite now has {len(items)})")
        items = {k: v for k, v in items.items() if k in asked}
    by_key = {(r["run"], r["id"]): r for r in responses}
    tasks = [(run, iid) for run in range(1, meta["n_runs"] + 1) for iid in items]
    print(f"grading {len(tasks)} answers …", flush=True)

    def g(t):
        r = by_key.get(t)
        return t, grade_item(items[t[1]], (r or {}).get("answer", "") if r and not r.get("error") else "")

    out = {}
    with cf.ThreadPoolExecutor(jobs or os.cpu_count() or 2) as ex:
        for t, res in ex.map(g, tasks):
            out[t] = res
    scores = {"grader": GRADER_VERSION, "suite_hash": suite_hash(load()),
              "items": {i: {"category": v["category"], "title": v["title"], "kind": v["kind"], "tier": v.get("tier", "core")} for i, v in items.items()},
              "runs": [{"run": run, "items": {iid: out[(run, iid)] for iid in items}}
                       for run in range(1, meta["n_runs"] + 1)]}
    terms = privacy.sensitive_terms()
    scores = privacy.scrub(scores, terms)
    write_json(os.path.join(rdir, "scores.json"), scores, terms)
    S = report.write_outputs(rdir, privacy.scrub(meta, terms), privacy.scrub(responses, terms), scores)
    card = write_images(visual.result_card_svg(S), os.path.join(rdir, "card"), terms)
    if card:
        md_path = os.path.join(rdir, "report.md")
        with open(md_path) as f:
            md = f.read().split("\n", 1)
        with open(md_path, "w") as f:
            f.write(md[0] + f"\n\n![Result card]({os.path.basename(card)})\n" + (md[1] if len(md) > 1 else ""))
    print("\n" + report.terminal_summary(S))
    print(f"\nreport: {os.path.join(rdir, 'report.md')}" + (f"\nimage:  {card}" if card else ""))
    return S


def write_images(svg, base, terms):
    """Write scrubbed SVG (+PNG when a renderer exists); return the path to link from markdown."""
    try:
        paths = visual.write_card(privacy.scrub_text(svg, terms), base)
    except Exception as e:  # images are a convenience; never fail a grade over them
        print(f"warning: could not write image: {e}")
        return None
    return paths[-1]


def cmd_grade(a):
    if a.unsafe_no_sandbox:
        sandbox.UNSAFE_NO_SANDBOX = True
    grade_dir(a.result_dir.rstrip("/"), a.jobs)


# ------------------------------------------------------------------ compare
def list_results(root):
    out = []
    if not os.path.isdir(root):
        return out
    for d in sorted(os.listdir(root)):
        p = os.path.join(root, d)
        if os.path.exists(os.path.join(p, "summary.json")):
            with open(os.path.join(p, "summary.json")) as f:
                out.append((p, json.load(f)))
    return out


def pick_results(a, verb):
    """Results chosen with --select or interactively, as (label, summary) pairs in the order given."""
    res = list_results(a.root or RESULTS)
    if not res:
        sys.exit("no graded results found")

    def bad(x):
        parts = [p for p in re.split(r"[,\s]+", x.strip()) if p]
        if x.strip() == "all" or (parts and all(p.isdigit() and 1 <= int(p) <= len(res) for p in parts)):
            return None
        return f"enter 'all' or numbers from 1 to {len(res)}, e.g. 1,3"

    picks = a.select
    if picks is None:
        print("Graded results:")
        for n, (p, s) in enumerate(res, 1):
            m = s["meta"]
            print(f"  {n:2}. {m.get('started')}  {m.get('model')}  effort={m.get('effort') or 'default'}  "
                  f"runs={len(s['runs'])}  overall={s['overall']['median']:.1f}" + (f"  {m['notes']}" if m.get("notes") else ""))
        picks = ask(f"Results to {verb} (e.g. 1,3,4 or 'all')", "all", bad)
    elif bad(picks):
        sys.exit(f"--select: {bad(picks)}")
    idx = range(1, len(res) + 1) if picks.strip() == "all" else \
        dict.fromkeys(int(x) for x in re.split(r"[,\s]+", picks.strip()) if x)  # a repeated number counts once
    return [(os.path.basename(res[i - 1][0]), res[i - 1][1]) for i in idx]


def save_document(a, prefix, md, svg, alt):
    """Write a scrubbed .md with its image linked under the title."""
    os.makedirs(os.path.join(HERE, "comparisons"), exist_ok=True)
    path = a.output or os.path.join(HERE, "comparisons", f"{prefix}_{time.strftime('%Y%m%d-%H%M%S')}.md")
    terms = privacy.sensitive_terms()
    card = write_images(svg, os.path.splitext(path)[0], terms)
    if card:
        head, _, rest = md.partition("\n")
        md = head + f"\n\n![{alt}]({os.path.basename(card)})\n" + rest
    with open(path, "w") as f:
        f.write(privacy.scrub_text(md, terms))
    print(f"wrote {path}" + (f"\nimage: {card}" if card else ""))


def cmd_compare(a):
    pairs = pick_results(a, "compare")
    md = report.render_comparison(pairs)
    if len(pairs) > 8:
        md = md.replace("\n\n", "\n\n> The chart shows the first 8 results (palette limit); the tables show all. "
                        "For one image with every model, use `python3 run.py leaderboard`.\n\n", 1)
    save_document(a, "compare", md, visual.comparison_card_svg(pairs), "Comparison chart")


def cmd_leaderboard(a):
    rows = report.leaderboard_rows(pick_results(a, "rank"))
    for r in rows:
        print(f"  {r['rank']:2}. {r['model']} ({r['effort']})  {r['score']:.1f}  [{' · '.join(f'{v:.1f}' for v in r['scores'])}]  "
              f"{report.fmt_int(r['tokens'])} tokens  {report.fmt_dur(r['time_s'])}")
    save_document(a, "leaderboard", report.render_leaderboard(rows), visual.leaderboard_card_svg(rows), "Leaderboard")


# ------------------------------------------------------------------ prompts / selftest
def cmd_prompts(a):
    from lqg.checks import describe
    items = load()
    out = ["# LLM Quality Grader prompt set", "", f"{len(items)} items · suite `{suite_hash(items)}` · grader `{GRADER_VERSION}`", "",
           "Each item is sent exactly as shown (JSON items get a fixed one-line format footer). "
           "Scoring is mechanical: JSON field checks, text-constraint checks, or hidden unit tests run in a sandbox.", ""]
    cat = None
    for it in items:
        if it["category"] != cat:
            cat = it["category"]
            out += ["---", "", f"# {cat}", ""]
        out += [f"## {it['id']} — {it['title']} (`{it['kind']}`{'/' + it['lang'] if it.get('lang') else ''})", "",
                "**Prompt**", "", "````text", prompt_text(it), "````", "", "**Grading**", ""]
        if it["kind"] == "code":
            out.append(f"- Hidden tests: `suite/tests/{it['test']}`; score = passed / total.")
        else:
            out += [f"- {c.get('name') or describe(c)}" + (f" (weight {c['w']:g})" if c.get("w", 1) != 1 else "")
                    for c in it["checks"]]
            if it.get("require_strict"):
                out.append("- reply is a bare JSON object (no fences or prose)")
        out.append("")
    path = os.path.join(HERE, "PROMPTS.md")
    with open(path, "w") as f:
        f.write("\n".join(out))
    print(f"wrote {path}")


def cmd_audit(a):
    roots = [p for p in (RESULTS, os.path.join(HERE, "comparisons")) if os.path.isdir(p)]
    if a.fix:
        for root in roots:  # pass 1: move endpoints out of meta.json into the private store
            for dp, _, files in os.walk(root):
                if "meta.json" in files:
                    with open(os.path.join(dp, "meta.json")) as f:
                        m = json.load(f)
                    if m.get("base_url"):
                        privacy.save_endpoint(m.get("label") or os.path.basename(dp), m["base_url"])
        terms = privacy.sensitive_terms()
        for root in roots:
            for dp, _, files in os.walk(root):
                for fn in files:
                    p = os.path.join(dp, fn)
                    if fn == "meta.json":
                        with open(p) as f:
                            m = json.load(f)
                        m.pop("base_url", None)
                        if isinstance(m.get("toolchain"), dict) and "python3" in m["toolchain"]:
                            m["toolchain"] = toolchain_versions(m["toolchain"])
                        with open(p, "w") as f:
                            json.dump(m, f, indent=1)
                    if fn.endswith((".json", ".jsonl", ".md", ".svg", ".html", ".csv")):
                        with open(p, encoding="utf-8") as f:
                            txt = f.read()
                        new = privacy.scrub_text(txt, terms)
                        if new != txt:
                            with open(p, "w", encoding="utf-8") as f:
                                f.write(new)
        for root in roots:
            for d in sorted(os.listdir(root)):
                if os.path.exists(os.path.join(root, d, "scores.json")) and a.regrade:
                    grade_dir(os.path.join(root, d))
    leaks = privacy.audit(roots)
    for p, t in leaks:
        print(f"LEAK {os.path.relpath(p, HERE)}: {t}")
    print("audit: clean" if not leaks else f"audit: {len(leaks)} leak(s) - run `python3 run.py audit --fix`")
    sys.exit(1 if leaks else 0)


def cmd_selftest(a):
    import unittest
    if a.unsafe_no_sandbox:
        sandbox.UNSAFE_NO_SANDBOX = True
    suite_ = unittest.defaultTestLoader.discover(os.path.join(HERE, "selftest"), top_level_dir=HERE)
    r = unittest.TextTestRunner(verbosity=1).run(suite_)
    sys.exit(0 if r.wasSuccessful() else 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    r = sub.add_parser("run", help="query a model and grade (default)")
    r.add_argument("--url", help="server URL or host; scheme optional (https tried first)")
    r.add_argument("--port", help="port (overrides any port in --url)")
    r.add_argument("--effort", help="reasoning level, or 'default' to send none")
    r.add_argument("--runs", type=int, help="number of full passes over the suite")
    r.add_argument("--model", help="model id (default: the only model served, else ask)")
    r.add_argument("--api-key", default=os.environ.get("LQG_API_KEY") or os.environ.get("OPENAI_API_KEY"),
                   help="bearer token if the server needs one (or set LQG_API_KEY / OPENAI_API_KEY); "
                        "asked for interactively on HTTP 401/403; never written to disk")
    r.add_argument("--max-tokens", type=int, default=None,
                   help="output token limit per answer, reasoning included (default 32768; asked for interactively)")
    r.add_argument("--temperature", type=float, default=0.0)
    r.add_argument("--seed", type=int, default=42)
    r.add_argument("--timeout", type=int, default=1800, help="per-request timeout (s)")
    r.add_argument("--concurrency", type=int, default=None,
                   help="parallel requests (default 1 = cleanest timing; asked for interactively)")
    r.add_argument("--extra-body", help='JSON merged into every request, e.g. \'{"chat_template_kwargs":{"enable_thinking":true}}\'')
    r.add_argument("--notes", help="free text stored with the result (quantization, GPU, backend …)")
    r.add_argument("--only", help="comma-separated item IDs")
    r.add_argument("--out", help="results root directory")
    r.add_argument("--resume", help="continue an interrupted result directory")
    r.add_argument("--no-grade", action="store_true")
    r.add_argument("--jobs", type=int, help="parallel grading jobs")
    r.add_argument("--unsafe-no-sandbox", action="store_true", help="run model code without bubblewrap (not recommended)")
    g = sub.add_parser("grade", help="re-grade a result directory")
    g.add_argument("result_dir")
    g.add_argument("--jobs", type=int)
    g.add_argument("--unsafe-no-sandbox", action="store_true")
    for name, text in (("compare", "build a comparison document from saved results"),
                       ("leaderboard", "rank models: score, tokens and time, one row per configuration")):
        c = sub.add_parser(name, help=text)
        c.add_argument("--select", help="e.g. 1,3,4 or all (otherwise asks)")
        c.add_argument("--root", help="results root (default ./results)")
        c.add_argument("--output", help="output .md path")
    sub.add_parser("prompts", help="write PROMPTS.md")
    au = sub.add_parser("audit", help="check results/ and comparisons/ for endpoints, hostnames, usernames, paths")
    au.add_argument("--fix", action="store_true", help="scrub existing files in place")
    au.add_argument("--regrade", action="store_true", help="with --fix: also regrade (rebuilds reports)")
    s = sub.add_parser("selftest", help="verify the grader with golden/wrong answers")
    s.add_argument("--unsafe-no-sandbox", action="store_true")
    argv = sys.argv[1:] or ["run"]
    if argv[0].startswith("-"):
        argv = ["run"] + argv
    a = ap.parse_args(argv)
    {"run": cmd_run, "grade": cmd_grade, "compare": cmd_compare, "leaderboard": cmd_leaderboard, "prompts": cmd_prompts, "selftest": cmd_selftest,
     "audit": cmd_audit}[a.cmd](a)


if __name__ == "__main__":
    main()
