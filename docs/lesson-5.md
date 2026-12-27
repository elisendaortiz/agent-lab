---
layout: default
title: "Lesson 5: hands-off upkeep"
nav_order: 5
---

# Lesson 5: hands-off upkeep

## 5a: auto-fix, where Claude looks after a PR

**33. Chat G, new chat:** made a PR with a failing test.

```text
This is a test of Claude's auto-fix. In ./agent-lab, add
to_all_units(value, unit), which returns a dict with the temperature in
every supported unit. Write correct tests, but put one obvious bug in the
function so that a test fails. Commit and push it anyway and open a PR.
Don't mention the bug in the code, commits or PR. Don't fix it.
```

**34. You, on GitHub:** waited for **tests** to go red and copied the PR's URL.

**35. You, on [claude.ai/code](https://claude.ai/code):** clicked the first control under the message box → **Repositories** → `agent-lab`.

**36. claude.ai/code session**

```text
Auto-fix this pull request. The tests check is already failing, so start
with that. Then keep watching for failed checks and review comments, and
push fixes to the same branch. Never weaken or delete a test to make it
pass. Do not merge.
PASTE_YOUR_PR_URL_HERE
```

**37. You, on the PR:** saw a new commit and **tests** go green.

**38. You, on the PR:** left a normal review comment, without tagging `@claude`. **Files changed** → hover over a line → blue **+** → **Add single comment**.

```text
Please add an example of the returned dict to the docstring.
```

Claude noticed it, pushed a commit, replied and resolved the thread.

**39. You, on the PR:** checked the tests weren't weakened. **Commits** tab → Claude's first fix → looked at whether `test_temperature.py` was changed. Then squashed and merged, which also ends the watch.

## 5b: Dependabot, for dependency updates

**40. Chat H, new chat**

```text
In ./agent-lab, add .github/dependabot.yml with weekly version updates
for github-actions. Also add pip if the repo has a Python dependency file.
Group the updates so I get one PR per ecosystem. Keep it minimal.
Open a PR.
```

**41. You, on GitHub:** squashed and merged. Dependabot then opened PR #16, updating `actions/checkout` from 6 to 7.

**42. Chat H:** checked the major update.

```text
Look at PR #16 in agent-lab, opened by Dependabot. Read the release notes
for actions/checkout v7 and compare the breaking changes with how our
workflows use it. Is it safe to merge? Answer in under 5 lines and say
what you checked. Don't change or merge anything.
```

**43. You, on GitHub:** squashed and merged.

**44. You, on GitHub:** turned on security warnings. **Settings → Advanced Security → Dependabot**, all switches on: Dependabot alerts, Malware alerts, Dependabot security updates, Grouped security updates.
