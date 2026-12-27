# agent-lab

A hands-on example of AI-assisted development with Claude Code. It shows how to let an agent write, review and maintain code on GitHub while automated checks and a human stay in control. The temperature converter in this repo is only an excuse to have a real project to practise on.

**Full step-by-step guide: https://elisendaortiz.github.io/agent-lab/**

## How Claude is used here

| What it does | How it's triggered | Where it's set up |
| --- | --- | --- |
| Follows standing rules for branches, tests and PRs | Read by Claude Code when it works in this repo | [CLAUDE.md](CLAUDE.md) |
| Builds features and makes requested changes | Mentioning `@claude` in an issue, PR comment or review | [claude.yml](.github/workflows/claude.yml) |
| Reviews pull requests and comments on problems | Automatically, when a PR is opened, updated, reopened or marked ready for review | [claude-code-review.yml](.github/workflows/claude-code-review.yml) |
| Auto-fix: watches a PR and fixes failed checks and review comments | By hand, from a [claude.ai/code](https://claude.ai/code) session | No file in the repo |

## Guardrails

- [Tests](.github/workflows/tests.yml) run on every pull request and on every push to `main`.
- `main` is protected: every change needs a pull request with passing tests.
- A human reviews and merges. Claude's [rules](CLAUDE.md) tell it never to merge.
- [Dependabot](.github/dependabot.yml), which is not AI, opens weekly pull requests to update the GitHub Actions used here.

## The workflow

Issue → `@claude` builds it → tests and automatic review run → a human judges the findings → `@claude` fixes them → a human checks and merges.

## The example project

A small Python module and command-line tool that converts temperatures between Celsius, Fahrenheit, Kelvin and Rankine.

```sh
python3 temperature.py 25 C F   # prints 77.00 F
```

Run the tests (requires `pytest`):

```sh
python3 -m pytest -v
```
