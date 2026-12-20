# Digital Controller – Design Assumptions

## 1. Project Overview

This project specifies the logic of a simulated digital controller using the supplied synthetic practice dataset.

The controller accepts four input signals:
- Reset
- Enable
- Input A
- Input B

It produces one output signal.

## 2. Input Signal Assumptions

| Signal | Assumption |
|---|---|
| Reset | Active-high reset. When asserted, output is forced to 0. |
| Enable | Controller operation is enabled when HIGH. |
| Input A | Binary input (0 or 1). |
| Input B | Binary input (0 or 1). |
| Expected Output | Reference output supplied in the practice dataset. |

## 3. Reset Assumption

Reset is interpreted as active-high based on the supplied practice records.

When Reset = 1, the expected output is 0 for all supplied combinations.

## 4. Enable Assumption

The output can become HIGH only when Enable = 1.

When Enable = 0, the expected output is 0.

## 5. Clock Assumption

The supplied dataset does not contain a clock signal or clock-frequency information.

Therefore, the initial specification treats the controller as combinational logic. No sequential or clocked behavior is assumed.

## 6. Input Constraints

Input A and Input B are assumed to accept binary values only (0 or 1), based on the supplied practice records.

Missing inputs and values outside the assumed binary range must be identified and flagged during validation. They must not be silently replaced with zero.

## 7. Output Logic

The Boolean relationship inferred from the 16 practice records is:

Y = NOT(Reset) AND Enable AND Input_A AND Input_B

The output becomes HIGH only when all four required conditions are satisfied.

## 8. Limitations

- Clocked operation is not specified.
- Electrical voltage levels are not specified.
- Reset timing and asynchronous/synchronous reset behavior are not specified.
- Invalid-input handling is a validation policy, not a behavior explicitly defined by the supplied dataset.

## 9. Source of Information

The assumptions and observations are based on:
- practice-data.csv
- data-dictionary.csv
- SWYNEX Task 1 project brief

This document records the initial design assumptions before implementation.