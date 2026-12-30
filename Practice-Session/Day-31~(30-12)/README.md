
# Day 31 – Python Loop-Based Programming Problems

**Date:** 30 December 2026  
**Collection:** Python – 50 Loop-Based Programming Problems

## Overview

Today's practice focuses on implementing Python programs using `for` loops, `while` loops, conditional statements, arithmetic operators and digit extraction.

The folder contains the original 50-problem question sheet and six individual Python files for Problems 01–06.

## Folder Structure

```text
Day-31~(30-12)/
└── 50 Loops HomeWork/
    ├── 00.py
    ├── 01. Print Numbers in Reverse Order.py
    ├── 02. Sum of Even and Odd Numbers.py
    ├── 03. Multiplication Table with Conditions.py
    ├── 04. Count Digits Greater Than 5.py
    ├── 05. Product of Digits.py
    └── 06. Check Strong Number.py
```

## Problems Recorded

| No. | Problem | Main Concepts |
|---:|---|---|
| 01 | Print Numbers in Reverse Order | `for` loop, `range()`, decrementing |
| 02 | Sum of Even and Odd Numbers | `for` loop, modulus, accumulators |
| 03 | Multiplication Table with Conditions | `for` loop, multiplication, `if` condition |
| 04 | Count Digits Greater Than 5 | `while` loop, `% 10`, `// 10`, counter |
| 05 | Product of Digits | `while` loop, digit extraction, accumulator |
| 06 | Check Strong Number | Strong Number logic and nested loops  |

## Concepts Covered

- `for` and `while` loops.
- Using `range()` to control loop execution.
- Even and odd number checking.
- Conditions inside loops.
- Digit extraction using `% 10` and `// 10`.
- Counter and accumulator variables.
- Nested loops for factorial calculation.

## Code Review Notes

These observations are from reading the source files. They are not confirmed execution or testing results.

| Program | Review Observation | Next Action |
|---|---|---|
| 01 | Uses `range(n, 0, -1)` to print from N down to 1. | Test positive N, 1 and 0. |
| 02 | `range(1, n)` excludes N itself. | Include N in the range and verify both examples. |
| 03 | Checks multiplication results and prints only even results. | Compare output formatting with the expected output. |
| 04 | Counts digits greater than 5. Negative inputs are not handled by the current loop condition. | Test zero, positive and negative inputs. |
| 05 | Multiplies extracted digits and handles zero separately. | Test numbers containing zero and negative inputs. |
| 06 | Current code prints numbers from 2 to 6 instead of checking a Strong Number. | Implement digit extraction, factorial calculation, sum and comparison. |

## Status

- [x] Original 50-problem worksheet recorded.
- [x] Individual files for Problems 01–06 recorded.
- [ ] Correct issues identified during code review.
- [ ] Execute all six programs.
- [ ] Test supplied examples and boundary cases.
- [ ] Continue with Problems 07–10.



---

*Part of my Python Practice Session learning journey.*
