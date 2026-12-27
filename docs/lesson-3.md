---
layout: default
title: "Lesson 3: guardrails"
nav_order: 3
---

# Lesson 3: guardrails

## 3a: GitHub runs the tests

**7. Chat C, new chat, Plan mode**

```text
Work only in ./agent-lab. Switch to main and pull the latest changes.
Then, on a new branch, add a GitHub Actions workflow that runs the
pytest tests on every pull request and on every push to main.
Name the job "tests". Keep it minimal, with read-only permissions.
Commit, push and open a PR. Do not merge it.
```

**8. You, on GitHub:** checked **tests** was green, squashed and merged.

## 3b: protect main

**9. You, on GitHub:** created the rule.

- **Settings → Rules → Rulesets → New ruleset → New branch ruleset**
- **Name:** `protect-main`
- **Enforcement status:** Active
- **Bypass list:** empty
- **Target branches:** Add target → Include default branch
- **Keep ticked:** Restrict deletions, Block force pushes
- **Tick:** Require a pull request before merging → Required approvals: `0`
- **Tick:** Require status checks to pass → Add checks → `tests`
- **Create**

**10. Chat C**

```text
Work only in ./agent-lab. Switch to main and pull the latest changes.
This is a test of our branch protection: on a new branch, introduce one
obvious bug in the Celsius to Fahrenheit conversion. Do not change the
tests. Commit, push and open a PR titled "TEST: do not merge".
Do not fix the bug and do not merge.
```

**11. You, on GitHub:** saw the merge blocked, then clicked **Close pull request** and **Delete branch**.

## 3c: standing rules

**12. Chat C**

```text
Work only in ./agent-lab. Switch to main and pull the latest changes.
On a new branch, create a CLAUDE.md with only these rules:
- Always work on a new branch from an up-to-date main.
- Every behaviour change needs a test. Run pytest before committing.
- Open a PR that says what changed, why, and how it was tested.
- Keep each PR to one topic.
- Never merge PRs or change repository settings. A human does that.
Also include the exact command to run the tests. Keep it under 20 lines.
Commit, push and open a PR.
```

**13. You, on GitHub:** read the file, squashed and merged.

**14. Chat D, new chat**

```text
In ./agent-lab, add support for Rankine and open a PR.
```

**15. You, on GitHub:** checked that Claude followed `CLAUDE.md` unprompted, then merged.
