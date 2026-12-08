
# Identify port services and count known and unknown ports.

SERVICES = {
    22: "ssh",
    25: "smtp",
    53: "dns",
    80: "http",
    443: "https"
}


def describe(port):
    """Return the service name or unknown for a given port."""
    return SERVICES.get(port, "unknown")


known = []
unknown = []

while True:
    value = input("Port (or done): ")

    if value == "done":
        break

    if not value.isdigit():
        print("Not a number.")
    else:
        port = int(value)
        service = describe(port)

        print(f"{port}: {service}")

        if service == "unknown":
            unknown.append(port)
        else:
            known.append(port)

print(f"Known: {len(known)}, Unknown: {len(unknown)}")
print(f"Unknown ports: {sorted(unknown)}")
