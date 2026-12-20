# SWYNEX – Digital Logic Controller
### VLSI Design Internship | Specify Logic

## 1. Project Overview

This project focuses on specifying and validating a simulated digital controller using a Boolean logic expression.

The objective is to understand the input conditions, derive the output logic, construct a truth table, document clock and reset assumptions, and validate the controller using test cases.

This is a synthetic practice project. It does not represent a real customer or production system.

## 2. Controller Logic

The controller has four inputs and one output.

| Signal | Description |
|---|---|
| R | Reset |
| E | Enable |
| A | Input A |
| B | Input B |
| Y | Output |

The inferred Boolean expression is:

**Y = NOT(R) AND E AND A AND B**

In Boolean algebra:

**Y = R' · E · A · B**

The output becomes HIGH only when reset is inactive and all the other required inputs are HIGH.

## 3. Assumptions

- Reset is assumed to be active-HIGH.
- When reset is HIGH, the output is forced LOW.
- Enable is active-HIGH.
- Inputs A and B are assumed to accept binary values 0 and 1.
- No clock signal is specified in the supplied dataset. Therefore, the initial logic specification is treated as combinational.
- Missing inputs and values outside the binary range are flagged as invalid rather than silently converted to zero.

These are documented design assumptions, not all explicitly defined requirements from the supplied data.

## 4. Tools Used

- Visual Studio Code – editing and project organization.
- Markdown – technical documentation.
- CSV files – input data and validation records.
- Python – Boolean logic evaluation and input validation.
- Online Python compiler – executing the Python test program.
- GitHub – intended project hosting and version control.

## 5. Project Structure

```text
SWYNEX-DigitalLogic-Controller/
│
├── documents/
│   ├── assumptions.md
│   ├── truth_table.md
│   └── change-log.md
│
├── original-inputs/
│   ├── data-dictionary.csv
│   ├── practice-data.csv
│   └── validation-template.csv
│
├── working/
│   ├── data-dictionary.csv
│   ├── practice-data.csv
│   └── validation-results.csv
│   
│
├── evidence/
│   ├── T01.png
│   ├── T02.png
│   └── T03.png
│
└── README.md
```

## 6. Validation Methodology

Three validation scenarios are used:

| Test ID | Test Scenario | Expected Behaviour |
|---|---|---|
| T01 | Normal operation | Produce the expected Boolean output |
| T02 | Missing input | Detect and report the missing input |
| T03 | Invalid input | Reject a value outside the assumed binary range |

Expected and observed results are recorded in `working/validation-results.csv`.

Screenshots of test execution are maintained in the `evidence/` directory.

## 7. Execution Procedure

1. Open the Python test program.
2. Execute it using a Python environment or online Python compiler.
3. Provide the test input values.
4. Observe the controller output.
5. Compare the observed result against the expected result.
6. Record the result in the validation CSV.
7. Preserve screenshots or test logs as evidence.

## 8. Limitations

- The project validates a Boolean logic model using software.
- It does not demonstrate physical hardware implementation.
- No clock frequency or sequential timing requirements were provided.
- Reset timing and synchronous/asynchronous reset behaviour are not specified.
- Electrical characteristics and hardware interfacing are outside the scope of this exercise.
- Missing-input and invalid-input handling are validation policies introduced for this practice implementation.

## 9. Conclusion

This project demonstrates the process of translating supplied digital input data into a documented logic specification, deriving a truth table, defining assumptions, and validating expected controller behaviour through test scenarios.

The project emphasizes traceability, input validation, reproducibility, and clear technical documentation.

---

**Project:** SWYNEX Digital Logic Controller  
**Task:** Specify Logic  
**Project Type:** Synthetic VLSI Design Practice
