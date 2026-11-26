---
name: pr
description: Open a pull request for the current branch, or with "babysit" go through its review comments and checks. Use for /pr.
argument-hint: "[babysit]"
disable-model-invocation: true
---

Use the GitHub CLI (`gh`) if it is installed and logged in (`gh auth status`). Otherwise use
plain git and let the user do the GitHub steps in the browser.

## /pr – open a pull request

1. If the branch is `main`, stop and suggest creating a branch.
2. Run the tests (see AGENTS.md). If they fail, stop and show why.
3. Read `git diff main...HEAD`. Stop and tell the user if a test was changed or removed
   just to make it pass, or if the diff contains passwords, keys or personal data.
4. Write a title and a description with `.github/pull_request_template.md`: what changed,
   why (refer to the backlog task) and how it was checked. Keep it short.
5. Show them to the user and wait for approval.
6. After approval, push with `git push -u origin <branch>`. Then either:
   - with `gh`: `gh pr create --base main --title "..." --body "..."`, or
   - without `gh`: give the user the title and description to paste, and the link
     `<repository URL>/compare/main...<branch>?expand=1`. Take the repository URL from
     `git remote get-url origin` (drop a trailing `.git`).

## /pr babysit – handle review comments

1. Read the review comments and checks: with `gh`, `gh pr view --comments` and
   `gh pr checks`. Without `gh`, ask the user to open the pull request in the browser and
   paste the comments and the result of the checks.
2. List them: who, what, file and line, and whether the checks passed.
3. Go through them one at a time: say whether you agree and why, propose the smallest fix,
   and wait for the user's decision.
4. After each accepted fix, run the tests and commit. Push only after the user approves.

Never merge, approve or resolve comments. Answer in the user's language.
