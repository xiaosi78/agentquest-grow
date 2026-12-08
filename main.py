"""One sentence to grow AgentQuest.

Prints the chosen growth idea: milestone badges that turn daily
check-ins into a collection.
"""

LINE = (
    "Let players mint a new badge at every check-in milestone \u2014 "
    "3, 7, 14, and 30 days \u2014 with each badge visibly rarer than "
    "the last, so keeping the streak alive becomes collecting the set."
)


def validate_line():
    """Check the printed sentence matches the expected string exactly."""
    assert isinstance(LINE, str)
    assert len(LINE) <= 200, "sentence must be at most 200 characters"
    assert LINE == (
        "Let players mint a new badge at every check-in milestone \u2014 "
        "3, 7, 14, and 30 days \u2014 with each badge visibly rarer than "
        "the last, so keeping the streak alive becomes collecting the set."
    )
    return True


if __name__ == "__main__":
    validate_line()
    print(LINE)
