---
layout: default
title: "Lesson 6: the full loop"
nav_order: 6
---

# Lesson 6: the full loop

**45. You, on GitHub:** created an issue called `Convert a temperature from the terminal`.

```text
Let me convert a temperature by running:
python temperature.py 25 C F

Done when:
- It prints the converted value and its unit, rounded to 2 decimals.
- It reuses convert_temperature and does not change how it behaves.
- Bad input (unknown unit, not a number, below absolute zero) prints a
  short error message instead of a traceback, and exits with a non-zero
  code.
- Running it without arguments shows how to use it.
- All of this is covered by tests, and the README has one example.
```

**46. Comment on the issue**

```text
@claude implement this issue.
```

**47. You, on the issue:** clicked the link in Claude's reply, then **Create pull request**.

**48. You, on the PR:** waited for green **tests** and for the review comments, then judged each finding.

- Rounding test didn't test rounding: fix, the most important.
- Huge numbers printed `inf` as if it worked: fix.
- `-0.00` was printed: cosmetic, but quick to fix.

**49. Comment on the PR**

```text
@claude fix the points from the review:
- If the result is not finite, print a short error and exit non-zero.
- Print 0.00 instead of -0.00.
- Add tests for both. Make the rounding test use 1 F to C, which should
  print -17.22 C.
Don't change anything else.
```

**50. You, on the PR:** waited for green checks on the new commit, then squashed and merged. Always look at the commit itself before merging too.
