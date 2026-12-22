"""Check a CSV of cases against the specified logic. Python 3, no extra packages."""
import csv, sys

INPUTS = ["reset", "enable", "input_a", "input_b"]

def logic(reset, enable, a, b):
    """Value of q after the next rising clock edge."""
    if reset:          # synchronous, active-high, highest priority
        return 0
    if not enable:     # disabled: clear
        return 0
    return a & b

def check(path):
    failures = 0
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print("ERROR: no data rows")
        return 1
    for r in rows:
        bad = [k for k in INPUTS + ["expected_output"] if r.get(k) not in ("0", "1")]
        if bad:
            detail = ", ".join(f"{k}={r.get(k)!r}" for k in bad)
            print(f"{r.get('case_id')}: REJECTED ({detail}; must be 0 or 1)")
            failures += 1
            continue
        got = logic(*(int(r[k]) for k in INPUTS))
        ok = got == int(r["expected_output"])
        failures += not ok
        print(f"{r['case_id']}: reset={r['reset']} enable={r['enable']} a={r['input_a']} "
              f"b={r['input_b']} expected={r['expected_output']} observed={got} "
              f"{'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {len(rows)} rows, {len(rows) - failures} passed, {failures} failed/rejected")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(check(sys.argv[1] if len(sys.argv) > 1 else "input/practice-data.csv"))
