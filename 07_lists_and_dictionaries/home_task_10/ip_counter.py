# Count IP addresses and find the most frequent IP address

def count_ips(ips):
    """Return a dictionary of IP addresses and their counts."""
    counts = {}

    for ip in ips:
        if ip in counts:
            counts[ip] += 1
        else:
            counts[ip] = 1

    return counts


def most_frequent(counts):
    """Return the most frequent IP address and its count."""
    best_ip = ""
    best_count = 0

    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]

    return (best_ip, best_count)


ips = input("IP addresses: ").split()

if not ips:
    print("No addresses.")
else:
    counts = count_ips(ips)

    print(f"Total: {len(ips)}")
    print(f"Unique: {len(counts)}")

    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")

    ip, count = most_frequent(counts)
    print(f"Most frequent: {ip} ({count})")