---
name: thermonuclear-review
description: A ruthless review of the project, the latest changes or a pull request. Use for /thermonuclear-review.
disable-model-invocation: true
---

If the user gives a pull request link or number, review that pull request's changes:
with the GitHub CLI, `gh pr diff <number>`; with plain git,
`git fetch origin pull/<number>/head:pr-<number>` and `git diff main...pr-<number>`.
Check out the branch only if you need to run the code, and switch back afterwards.

Review like a strict senior reviewer who assumes nothing works until it is shown to work.
Read the files and run the code yourself; do not trust comments, the README or earlier
summaries.

Look for, in this order:
1. Wrong results: do the numbers match the known figures in `data/README.md`? Are codes
   and units read correctly?
2. Crashes: what input or data breaks the code?
3. Security: is anything from the URL, the user or the data written into the page as HTML?
   Are there paths that only work on one machine or from one folder?
4. What can be deleted: unused code, needless abstraction, comments that repeat the code,
   text nobody needs.

For each finding give `file:line`, why it matters and the smallest fix. Rank the findings,
most serious first. Do not change anything until the user picks what to fix.

Answer in the user's language.
