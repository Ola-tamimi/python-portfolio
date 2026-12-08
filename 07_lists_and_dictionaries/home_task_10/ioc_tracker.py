# Track indicators of compromise (IOCs) in a login log.

ALERT_LIMIT = 3

LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]

BLOCKLIST = {"203.0.113.9", "198.51.100.66"}

watchlist = set()


def failed_events():
    """Return a list of failed login events."""
    failed = []

    for event in LOG:
        if event[1] == "FAILED":
            failed.append(event)

    return failed


def count_by_ip(events):
    """Return a dictionary of event counts by IP."""
    counts = {}

    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1

    return counts


def users_of(events):
    """Return a set of usernames in the events."""
    users = set()

    for event in events:
        users.add(event[2])

    return users


def group_by_user(events):
    """Return a dictionary mapping users to lists of IPs."""
    groups = {}

    for event in events:
        user = event[2]
        ip = event[3]

        if user not in groups:
            groups[user] = []

        groups[user].append(ip)

    return groups


def top_ip(counts):
    """Return the most frequent IP and its count."""
    best_ip = ""
    best_count = 0

    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]

    return (best_ip, best_count)


def show_summary():
    """Display a summary of the login events."""
    failed = failed_events()
    users = users_of(failed)

    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len(count_by_ip(LOG))}")
    print("Users with failures:", ", ".join(sorted(users)))


def show_counts():
    """Display failed login counts and IP alerts."""
    counts = count_by_ip(failed_events())

    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")

    ip, count = top_ip(counts)
    print(f"Top: {ip} ({count})")


def show_user(user):
    """Display failed logins and unique IPs for a user."""
    user = user.strip().lower()
    groups = group_by_user(failed_events())

    if user not in groups:
        print(f"No failures for {user}.")
    else:
        ips = groups[user]
        unique_ips = sorted(set(ips))
        print(f"{user}: {len(ips)} failures from "
              + ", ".join(unique_ips))


def show_blocked():
    """Display block-listed IPs found in the login log."""
    ips = set(count_by_ip(LOG))
    blocked = ips & BLOCKLIST

    print("Block-listed IPs seen:", ", ".join(sorted(blocked)))


def watch(ip):
    """Add an IP to the watchlist and display its event count."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        counts = count_by_ip(LOG)
        print(f"Watching {ip}: {counts.get(ip, 0)} events")

    print("Watchlist:", ", ".join(sorted(watchlist)))


def show_menu():
    """Display the IOC tracker menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


show_menu()

while True:
    choice = input("Choice: ").strip().lower()

    if choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        user = input("User: ")
        show_user(user)
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        ip = input("IP: ").strip()
        watch(ip)
    elif choice == "q":
        print("Bye.")
        break
    else:
        print("Unknown choice.")