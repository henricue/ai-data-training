---
name: pr
description: Write a pull request description for the current branch and open the pull request. Use for /pr.
disable-model-invocation: true
---

1. Check the branch. If it is `main`, stop and suggest creating a branch first.
2. Run the tests (see AGENTS.md). If they fail, tell the user and stop.
3. Read the diff against the base branch (`git diff main...HEAD`) and the commits. Check that
   no test was changed or removed just to make it pass, and that no passwords, keys or personal
   data are included.
4. Write the description with `.github/pull_request_template.md`: what changed, why (refer to
   the backlog task) and how it was checked. Keep it short; the diff shows the details.
5. Show the title and the description to the user and wait for approval.
6. After approval, push the branch and open the pull request with the GitHub tools you have.
   If you cannot, give the user the text to paste and tell them to open the pull request on
   GitHub.

Never merge. Answer in the user's language.
