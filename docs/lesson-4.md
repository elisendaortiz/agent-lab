---
layout: default
title: "Lesson 4: Claude inside GitHub"
nav_order: 4
---

# Lesson 4: Claude inside GitHub

## 4a: one-time setup

**16. You, on GitHub:** installed the app from [github.com/apps/claude](https://github.com/apps/claude) → **Only select repositories** → `agent-lab`.

**17. You, in VS Code's terminal:** ran `claude setup-token` and copied the token. Never paste it into a chat.

**18. You, on GitHub:** saved it in **Settings → Secrets and variables → Actions → New repository secret**, named `CLAUDE_CODE_OAUTH_TOKEN`.

**19. You, on GitHub:** checked you're the only person with write access.

- **Why:** anyone with write access can tag `@claude`, and each run uses **your** Claude subscription.
- **Settings → Collaborators:** nobody listed, no pending invites.
- **Settings → GitHub Apps:** only apps you recognise, such as Claude.
- **Settings → Deploy keys:** empty.
- Strangers can still write issues in a public repo, so only tag `@claude` on text you've read and trust.

**20. Chat E, new chat, Plan mode**

```text
In ./agent-lab, add .github/workflows/claude.yml based on the official
example in anthropics/claude-code-action (examples/claude.yml), so Claude
responds to @claude in issues and PR comments. Authenticate with
claude_code_oauth_token from the CLAUDE_CODE_OAUTH_TOKEN secret, not an
API key. Open a PR.
```

**21. You, on GitHub:** squashed and merged. `@claude` only works once this file is on `main`.

## 4b: give @claude a task

**22. You, on GitHub:** created an issue called `Convert a list of temperatures`.

```text
Add a function convert_temperatures(values, from_unit, to_unit) that
converts a list of temperatures and returns a list.

Done when:
- It reuses convert_temperature instead of repeating the formulas.
- An invalid value raises the same ValueError as convert_temperature.
- An empty list returns an empty list.
- All of this is covered by tests.
```

**23. Comment on the issue**

```text
@claude implement this issue.
```

**24. You, on the issue:** clicked the link in Claude's reply, then **Create pull request**.

**25. Comment on the PR**

```text
@claude does the error say which item in the list was invalid?
If not, include its position and add a test.
```

**26. You, on GitHub:** checked **Files changed**, squashed and merged.

## 4c: automatic reviews

**27. Chat F, new chat, Plan mode.** Our first version used a plugin that went green but posted nothing, so we replaced it. This is one clean prompt for the version that worked:

```text
In ./agent-lab, add .github/workflows/claude-code-review.yml, which uses
anthropics/claude-code-action to review every pull request when it is
opened, updated, reopened or marked ready for review.
- Use a plain prompt, not a plugin: read the full diff, compare the code
  with its docstrings and PR description, look for bugs, edge cases and
  missing tests, and never skip small PRs.
- Post each problem as an inline comment, and always finish with one
  summary comment, even if nothing is wrong.
- In claude_args, allow only the inline comment tool, gh pr diff,
  gh pr view and gh pr comment.
- Permissions: contents: read, pull-requests: write, id-token: write.
- Use claude_code_oauth_token from the CLAUDE_CODE_OAUTH_TOKEN secret.
Open a PR.
```

**28. You, on GitHub:** squashed and merged.

**29. Chat F:** planted a bug that the tests miss.

```text
This is a test of our automatic reviewer. In ./agent-lab, from an updated
main, add is_freezing(value, unit), documented as "True at or below the
freezing point of water". On purpose, use < instead of <=. Add tests, but
none for exactly 0 °C. Don't mention the bug in the code, commits or PR.
Open a PR.
```

**30. You, on the PR:** saw green tests, and a review comment that caught the bug.

**31. Comment on the PR**

```text
@claude fix the issue from the review: use <= and add tests for the exact
freezing point in every supported unit. Don't change anything else.
```

**32. You, on GitHub:** checked the fix, clicked **Resolve conversation**, squashed and merged.
