---
layout: default
title: "Lesson 2: review, fix, merge"
nav_order: 2
---

# Lesson 2: review, fix, merge

**2. Chat B (reviewer), new chat**

```text
Review this PR: https://github.com/elisendaortiz/agent-lab/pull/1
The local clone is in ./agent-lab. Only work inside that folder.
```

**3. You:** decided which findings mattered (yes to NaN, no to float noise).

**4. Chat B (reviewer)**

```text
Post only point 2 on the PR, as an inline comment on the relevant line
in temperature.py. Ask for a math.isnan check that raises ValueError,
plus a test. Leave out point 1.
```

**5. Chat A (author)**

```text
Read the review comments on
https://github.com/elisendaortiz/agent-lab/pull/1
Address them on the same branch, in ./agent-lab only. Run the tests,
commit and push. Then reply to the comment saying what you changed
and which commit has it. Do not merge.
```

**6. You, on GitHub:** checked the commit, clicked **Resolve conversation**, then **Squash and merge**.
