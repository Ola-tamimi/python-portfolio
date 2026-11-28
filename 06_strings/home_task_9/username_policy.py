
# Home Task 9 - Bronze 2
# Username Policy

MIN_LENGTH = 3
MAX_LENGTH = 12

def clean(username):
    return username.strip().lower()


def bad_character(username):
    for char in username:
        if not (char.isalpha() or char.isdigit() or char == "_"):
            return char

    return ""


def policy_problem(username):
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return "length must be 3 to 12."

    if not username[0].isalpha():
        return "it must start with a letter."

    char = bad_character(username)

    if char != "":
        return f"the character {char} is not allowed."

    return ""


# Main Program
username = input("New username: ")
username = clean(username)

problem = policy_problem(username)

if problem == "":
    print(f"Accepted [{username}].")
else:
    print(f"Rejected [{username}]: {problem}")
