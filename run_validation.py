"""Specify logic: Y = (NOT reset) AND enable AND input_a AND input_b
Reset is active-high and overrides everything. Inputs must be '0' or '1';
anything else is rejected (INVALID), never silently replaced."""
import csv, sys

def model(row):
    vals = {}
    for k in ("reset", "enable", "input_a", "input_b"):
        v = (row.get(k) or "").strip()
        if v not in ("0", "1"):
            return "INVALID"
        vals[k] = int(v)
    return str(int((not vals["reset"]) and vals["enable"] and vals["input_a"] and vals["input_b"]))

def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

log = open("evidence/test_log.txt", "w")
def say(s):
    print(s); log.write(s + "\n")

# 1. Full truth table vs supplied expected_output
rows = read("input/practice-data.csv")
say(f"Loaded {len(rows)} records from input/practice-data.csv")
mism = 0
with open("output/truth_table.csv", "w", newline="") as f, open("output/working_output.csv", "w", newline="") as g:
    w = csv.writer(f); w.writerow(["case_id","reset","enable","input_a","input_b","output_Y"])
    w2 = csv.writer(g); w2.writerow(["case_id","reset","enable","input_a","input_b","expected_output","observed_output","match"])
    for r in rows:
        o = model(r)
        m = "PASS" if o == r["expected_output"] else "FAIL"
        mism += m == "FAIL"
        w.writerow([r["case_id"], r["reset"], r["enable"], r["input_a"], r["input_b"], o])
        w2.writerow([r["case_id"], r["reset"], r["enable"], r["input_a"], r["input_b"], r["expected_output"], o, m])
        say(f'{r["case_id"]} r={r["reset"]} en={r["enable"]} a={r["input_a"]} b={r["input_b"]} exp={r["expected_output"]} obs={o} {m}')
say(f"Truth-table mismatches: {mism} of {len(rows)}")

# 2. Validation cases
tests = [
 ("T01","Normal input","Y=1 for reset=0,enable=1,a=1,b=1 (record T08)",{"reset":"0","enable":"1","input_a":"1","input_b":"1"},"1"),
 ("T02","Missing or empty input","INVALID (rejected, not defaulted) for input_b empty (synthetic)",{"reset":"0","enable":"1","input_a":"1","input_b":""},"INVALID"),
 ("T03","Constraint violation","INVALID for input_a=2, violating the binary-only constraint (synthetic)",{"reset":"0","enable":"1","input_a":"2","input_b":"1"},"INVALID"),
 ("T04","Reset override","Y=0 for reset=1 with enable=a=b=1 (record T16)",{"reset":"1","enable":"1","input_a":"1","input_b":"1"},"0"),
]
with open("output/validation.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"])
    for tid,name,desc,inp,exp in tests:
        obs = model(inp)
        pf = "PASS" if obs == exp else "FAIL"
        say(f"{tid} {name}: input={inp} expected={exp} observed={obs} {pf}")
        w.writerow([tid,name,desc,f"Y={obs}" if obs!="INVALID" else "INVALID",pf,"evidence/test_log.txt (run_validation.py output); input "+str(inp)])
