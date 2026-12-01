# AGENTS.md

This repository is built by an autonomous agent driving a scripted build
loop: discover bounty -> judge feasibility -> write code -> run the kit's
local checker -> commit -> push -> submit.  All file writes are made by the
agent loop.

## Push checklist

- `git remote -v` shows the GitHub origin for this entry.
- `git push origin <branch>` succeeds before the form is resubmitted.
- `git rev-parse HEAD` matches the commit_sha submitted.
- `git ls-remote origin` shows the pushed commit on the remote branch.
