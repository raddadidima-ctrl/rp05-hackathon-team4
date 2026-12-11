import pytest

from rules import can_register, team_status

# ------------------------------------------------------------
# OUR TEST CASES
# Each line is one test case (see 2.2 in the workbook).
# Inputs, expected result, then # and the case ID.
# TC1-TC2 live in LIMIT_CASES and TC3-TC4 in SPECIAL_CASES.
# ------------------------------------------------------------

# can_register(members, has_designer, hours_before_start)  ->  True or False
LIMIT_CASES = [
    (4, True, 72, True),              # example: normal team
    (3, True, 48, True),              # TC1: boundary — min members AND exactly at the sign-up cut-off
    (2, True, 72, False),             # TC2: just below min members — must be rejected
]

# team_status(members, hours_since_drop)  ->  "active", "waiting" or "cancelled"
SPECIAL_CASES = [
    (3, 5, "active"),                 # example: team still has enough members
    (2, 23, "waiting"),               # TC3: short team, 1 hour before the 24-hour grace ends
    (2, 24, "cancelled"),             # TC4: short team, exactly at the 24-hour grace boundary
]


# Don't change anything below this line.


@pytest.mark.parametrize("members, has_designer, hours_before_start, expected", LIMIT_CASES)
def test_limits(members: int, has_designer: bool, hours_before_start: int, expected: bool) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = can_register(members, has_designer, hours_before_start)
    # Assert
    assert result is expected


@pytest.mark.parametrize("members, hours_since_drop, expected", SPECIAL_CASES)
def test_special_rule(members: int, hours_since_drop: int, expected: str) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = team_status(members, hours_since_drop)
    # Assert
    assert result == expected
