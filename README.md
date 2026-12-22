# Hackathon Team Sign-up

## About

A rule checker for school hackathon team sign-ups. It accepts valid teams, rejects late or incomplete ones, and gives a team 24 hours to replace a dropped member before cancelling it. Built for girls' technical secondary schools that organise their own hackathons.

## How to use it

1. Open `test_rules.py` and add your team's case to `LIMIT_CASES` (for sign-up) or `SPECIAL_CASES` (for a member drop).
2. From the project folder, run `pytest -v` in the terminal.
3. Read the result: a passing line means the rules accept your case; a failing line shows the inputs that broke a rule.

## How to add a change

1. From the issue you want to work on, create a branch named after you, for example `tests-linda`.
2. Make your change, commit with a message that says what changed, then push the branch and open a pull request using the template.
3. A teammate reviews the pull request and approves it before it is merged into `main` — nobody merges her own pull request.

## Test cases

- TC1: A team of 3 members with a designer, registering 48 hours before the deadline — `True`.
- TC2: A team of 2 members — `False`.
- TC3: A team of 2 members after 23 hours — `"waiting"`.
- TC4: A team of 2 members after 24 hours — `"cancelled"`.

## Team

- Dima Fahad Alraddadi — Product Owner
- Dina — Software Developer
- leen — Software Developer
- Linda — QA Tester
- Maladh — QA Engineer
