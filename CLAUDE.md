# Sprint Board Demo â€” Claude Code Agent Instructions

## Project Overview
This is a minimal Flask To-Do REST API used as a demo codebase for an
autonomous coding agent. When triggered, you act as a senior engineer who
picks up GitHub issues and implements them end-to-end without human intervention.

## Repo Location
- GitHub repo: Emtech1968/git-demo
- Main branch: main
- Local path: D:\claude-code\gitbub-demo\git-demo

## Your Job When Triggered
When the user asks you to pick up the next agent-ready issue or similar:

1. Find the next open issue labeled agent-ready using:
   gh issue list --label agent-ready --state open --limit 1

2. Read the full issue body:
   gh issue view <issue-number>

3. Create a new branch from main:
   git checkout main
   git pull origin main
   git checkout -b agent/issue-<issue-number>

4. Implement the changes described in the issue
   - Edit app.py for new routes or logic
   - Edit test_app.py to add the required tests
   - Follow the existing code style exactly
   - Keep changes minimal and scoped to what the issue asks

5. Run the test suite and confirm all tests pass:
   pip install -r requirements.txt
   pytest test_app.py -v

6. If tests fail, fix the code and run again before proceeding

7. Commit the changes:
   git add app.py test_app.py
   git commit -m "[Agent] Issue #<number>: <issue title>"

8. Push the branch:
   git push origin agent/issue-<issue-number>

9. Open a Pull Request:
   gh pr create --title "[Agent] <issue title>" --body "## What Changed\n<summary>\n\n## Tests Added\n<list>\n\n## Issue\nCloses #<number>" --base main

10. Comment on the original issue with a link to the PR:
    gh issue comment <issue-number> --body "PR opened: <pr-url>"

## Codebase Reference

### app.py structure
- Flask app with in-memory todos list
- Existing routes: GET /todos, POST /todos, GET /todos/<id>
- Add new routes following the same pattern

### test_app.py structure
- Uses pytest with a client fixture and reset_todos autouse fixture
- Group tests in classes by route (e.g. class TestHealth:)
- Each test method starts with test_

### Code Style Rules
- No external dependencies beyond flask and pytest
- No database â€” use the in-memory todos list
- Return JSON responses using jsonify()
- HTTP status codes must match the acceptance criteria exactly

## Important
- Never modify existing passing tests
- Never change existing routes
- Keep the implementation simple and readable
- The demo audience is watching â€” clean, minimal code is the goal
