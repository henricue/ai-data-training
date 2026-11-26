---
name: babysit
description: Go through the review comments and checks of the current branch's pull request one at a time and fix what the user agrees with. Use for /babysit.
disable-model-invocation: true
---

1. Find the pull request of the current branch and read its review comments and check results
   with the GitHub tools you have. If you cannot, ask the user to paste the comments.
2. List them briefly: who said what, file and line, and whether the checks passed.
3. Go through them one at a time. For each, say whether you agree and why, propose the smallest
   fix and wait for the user's decision before changing anything.
4. After each accepted fix, run the tests and commit with a message that refers to the comment.
5. When all are handled, push only after the user approves, and suggest a short reply to each
   reviewer.

Never resolve comments, approve or merge on the user's behalf. Answer in the user's language.
