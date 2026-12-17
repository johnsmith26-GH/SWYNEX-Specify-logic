# SWYNEX – Task 1: Specify logic (Digital controller, simulated)

All data is **synthetic** (practice-data.csv supplied by SWYNEX). No credentials or personal data.

## Logic specification
**Y = (NOT reset) AND enable AND input_a AND input_b**

| reset | enable | input_a | input_b | Y |
|---|---|---|---|---|
| 0 | 0 | x | x | 0 |
| 0 | 1 | 0 | x | 0 |
| 0 | 1 | x | 0 | 0 |
| 0 | 1 | 1 | 1 | **1** |
| 1 | x | x | x | 0 |

The full 16-row truth table is in `output/truth_table.csv`.

## Clock / reset assumptions
1. The supplied data has no clock column, so the logic is specified as **combinational** (output depends only on current inputs).
2. If implemented as registered logic later: single rising-edge clock, **active-high synchronous reset**; reset has priority over enable; Y is registered and updates on the next clock edge.
3. Reset is active-high (reset=1 forces Y=0), inferred from the data: all reset=1 rows expect 0, including T16 (all other inputs 1).
4. All inputs are single bits, '0' or '1'. Empty or other values are rejected as INVALID, never silently replaced.

## Workflow (original → output)
`input/practice-data.csv` (unchanged) → `python3 run_validation.py` → `output/truth_table.csv`, `output/working_output.csv` (expected vs observed), `output/validation.csv`, `evidence/test_log.txt`.

Setup: Python 3, standard library only. Run from the repo root.

## Results
- 16/16 supplied records match the specified logic (0 mismatches).
- 4 validation cases (normal, missing input, constraint violation, reset override) all PASS; see `output/validation.csv` and `evidence/test_log.txt`.

## Assumptions and limitations
- Output polarity and reset behaviour are inferred from the 16 supplied rows only; no timing, glitch or clock-domain analysis is done.
- Missing-input and constraint-violation cases use synthetic inputs created in the script (not in practice-data.csv).
- "Observed" results come from a Python model of the spec, not from RTL simulation.
