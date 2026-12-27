---
layout: default
title: "Cheat sheet"
nav_order: 7
---

# Remember

- One chat writes, a fresh chat reviews, and you decide and merge.
- Prompts are requests. GitHub rules are enforced.
- Keep `CLAUDE.md` short. If Claude repeats a mistake, add a rule.
- In a multi-repo folder, name the repo in every prompt. Each repo can have its own `CLAUDE.md`.
- A good issue has a "Done when" list, because nobody is there to answer questions.
- Tests and reviews catch different bugs. You want both.
- A green review check only means the job ran. Look for the actual comment.
- Reviewers can be wrong. Judge each finding before asking for fixes.
- Green checks aren't enough to merge. Look at the commit, because the agent wrote the tests too.
- When an agent turns a red test green, check that it fixed the code, not the test.
- To start a PR's checks again, close and reopen it.
- Use `@claude` for one task. Use auto-fix to have a whole PR looked after. Don't use both on the same comment.
- Dependabot: small updates are usually safe. For major ones (6 to 7), check the breaking changes first.
- At a new job, ask which AI tools are allowed on company code before connecting anything.
