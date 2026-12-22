# SWYNEX Task 01: Specify logic

Specification of a simulated digital controller (fictional practice case).

**Logic:** `q(next) = ~reset & enable & input_a & input_b`
Full table: [output/truth_table.md](output/truth_table.md)

## Signals
| Signal | Direction | Meaning |
|---|---|---|
| clk | in | Clock (added by assumption; not in the data) |
| reset | in | 1 = clear output |
| enable | in | 1 = allow operation |
| input_a, input_b | in | 1-bit data |
| q | out | 1-bit registered output (`expected_output` in the data) |

## Clock and reset assumptions
These are my design decisions; the supplied data has no clock or timing information.
1. Single clock domain; q updates only on the rising edge.
2. Reset is synchronous and active-high.
3. Priority: reset, then enable, then data.
4. enable = 0 clears q. The data expects 0 for every disabled row; a "hold previous value" design could not guarantee that.
5. Inputs are synchronous to clk and meet setup and hold times.
6. q is unknown at power-up until the first rising edge with defined inputs; apply reset for at least one edge at start.
7. No clock frequency is specified.

## Workflow (original to output)
1. Copied the supplied files unchanged into `input/`.
2. Recorded the assumptions above.
3. Derived the logic: the only row with output 1 is T08 (reset=0, enable=1, a=1, b=1).
4. Wrote the truth table (`output/`). The CSV copy has the same values as the input.
5. Wrote `src/check_logic.py` and ran the tests.

## Reproduce
Python 3 only. From the repository root:

    python3 src/check_logic.py input/practice-data.csv
    python3 src/check_logic.py tests/synthetic_missing_input.csv
    python3 src/check_logic.py tests/synthetic_constraint_violation.csv

The first exits with 0; the other two exit with 1 by design.
Files in `tests/` are **synthetic** examples (S01, S02).

## Validation
See [output/validation-results.csv](output/validation-results.csv) and `evidence/`.

## Limitations
- The checker is a Python reference model, not HDL simulation or synthesis.
- Clock behaviour, reset timing and power-up state are specified but not tested.
- No timing, area or power analysis; no hardware testing.
- Unknown (X) and high-impedance (Z) values are not modelled.
