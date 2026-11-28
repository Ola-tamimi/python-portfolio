
# Home Task 9 - Silver
# Bug Hunt 9

LINE = "09:02 FAILED user=Admin ip=192.0.2.7"
def get_time(line):
    """Return the time: the first 5 characters."""
    # Bug 1 - semantic: the time needs 5 characters, not 4.
    return line[0:5]


def get_user(line):
    """Return the user name in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]

    # Bug 2 - semantic: lower() returns a new string; keep it.
    user = user.lower()
    return user


def is_failed(line):
    """Return True if the line reports a failed login."""
    # Bug 3 - semantic: string comparisons are case-sensitive.
    return "failed" in line.lower()


def hide_first(user):
    """Return user with its first letter replaced by *."""
    # Bug 4 - runtime: strings are immutable; create a new string.
    return "*" + user[1:]


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")

# Bug 5 - runtime: len() is a function, not a string method.
print(f"Length: {len(LINE)}")

