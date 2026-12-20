# Digital Controller – Truth Table and Boolean Logic

## 1. Objective

To derive and document the Boolean logic of the simulated digital controller using the 16 records supplied in practice-data.csv.

## 2. Input and Output Signals

| Signal | Description |
|---|---|
| R | Reset |
| E | Enable |
| A | Input A |
| B | Input B |
| Y | Output |

## 3. Number of Input Combinations

The controller has four binary input signals.

Each input can have two possible values (0 or 1).

Total combinations:

2^4 = 16

Therefore, the truth table contains 16 combinations.

## 4. Truth Table

| Case | R | E | A | B | Y |
|---|---|---|---|---|---|
| T01 | 0 | 0 | 0 | 0 | 0 |
| T02 | 0 | 0 | 0 | 1 | 0 |
| T03 | 0 | 0 | 1 | 0 | 0 |
| T04 | 0 | 0 | 1 | 1 | 0 |
| T05 | 0 | 1 | 0 | 0 | 0 |
| T06 | 0 | 1 | 0 | 1 | 0 |
| T07 | 0 | 1 | 1 | 0 | 0 |
| T08 | 0 | 1 | 1 | 1 | 1 |
| T09 | 1 | 0 | 0 | 0 | 0 |
| T10 | 1 | 0 | 0 | 1 | 0 |
| T11 | 1 | 0 | 1 | 0 | 0 |
| T12 | 1 | 0 | 1 | 1 | 0 |
| T13 | 1 | 1 | 0 | 0 | 0 |
| T14 | 1 | 1 | 0 | 1 | 0 |
| T15 | 1 | 1 | 1 | 0 | 0 |
| T16 | 1 | 1 | 1 | 1 | 0 |

## 5. Boolean Logic Derivation

From the supplied practice dataset, the output becomes 1 only for the following combination:

R = 0, E = 1, A = 1, B = 1.

The corresponding Boolean expression is:

Y = NOT(R) AND E AND A AND B

Or:

Y = R' · E · A · B

## 6. Logic Explanation

- NOT operation: Inverts the Reset signal.
- AND operation: Requires all specified conditions to be satisfied.
- Output: Becomes HIGH only when Reset is LOW and Enable, Input A and Input B are HIGH.

For all other combinations, the output remains LOW.

## 7. Verification

The derived Boolean expression was evaluated against all 16 supplied practice records.

The expression reproduces all 16 expected_output values.

## 8. Conclusion

The supplied practice dataset describes a four-input combinational logic relationship with one output.

The output is HIGH only for the T08 input combination.

The derived Boolean expression is:

Y = R' · E · A · B

Source: SWYNEX practice-data.csv and data-dictionary.csv.

Note: This is a logic interpretation of the supplied practice data, not a separately supplied hardware implementation specification.