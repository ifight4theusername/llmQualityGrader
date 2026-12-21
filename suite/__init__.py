"""The prompt suite. load() returns every item in ID order."""
import hashlib
import json


def load():
    from suite import a_electrical, b_automotive, c_code, d_bugs, e_business, f_instructions, g_honesty
    from suite import hard_ab, hard_cd, hard_efg
    items = []
    for mod in (a_electrical, b_automotive, c_code, d_bugs, e_business, f_instructions, g_honesty,
                hard_ab, hard_cd, hard_efg):
        for it in mod.ITEMS:
            it.setdefault("tier", "core")
            items.append(it)
    ids = [i["id"] for i in items]
    assert len(ids) == len(set(ids)), "duplicate item IDs"
    return sorted(items, key=lambda i: i["id"])


def suite_hash(items) -> str:
    """Hash of every prompt + check description + test file, so runs record exactly what was asked/graded."""
    import os
    from lqg.checks import describe
    h = hashlib.sha256()
    here = os.path.dirname(os.path.abspath(__file__))
    for it in items:
        h.update(it["id"].encode() + it["prompt"].encode())
        for c in it.get("checks", []):
            h.update((c.get("name") or describe(c)).encode())
        if it["kind"] == "code":
            with open(os.path.join(here, "tests", it["test"]), "rb") as f:
                h.update(f.read())
    return h.hexdigest()[:16]
