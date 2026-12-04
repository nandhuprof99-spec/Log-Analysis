from datetime import datetime

print("WINDOWS LOG ANALYSIS")
print("--------------------")

log_file = "Logs/security_log.txt"

try:
    with open(log_file, "r") as file:
        logs = file.readlines()

    failed_count = 0
    successful_count = 0
    timeline = []
    failed_users = {}

    for log in logs:

        if "4625" in log:
            failed_count += 1

            if "User:" in log:
                username = log.split("User:")[1].split("-")[0].strip()

                failed_users[username] = failed_users.get(username, 0) + 1

        elif "4624" in log:
            successful_count += 1

        parts = log.strip().split(" ", 2)

        if len(parts) == 3:
            event_time = parts[0] + " " + parts[1]
            event_details = parts[2]

            try:
                datetime.strptime(event_time, "%Y-%m-%d %H:%M:%S")
                timeline.append((event_time, event_details))
            except ValueError:
                print("Invalid timestamp:", event_time)

    print("\nLOGIN ACTIVITY SUMMARY")
    print("--------------------")
    print("Total log entries:", len(logs))
    print("Failed login events:", failed_count)
    print("Successful login events:", successful_count)
    print("Total login attempts:", failed_count + successful_count)

    if failed_count >= 3:
        print("ALERT: Multiple failed login attempts detected!")
    else:
        print("Status: Normal")

    print("\nFAILED LOGIN BY USER")
    print("--------------------")

    for username, count in failed_users.items():
        print(username, ":", count)

        if count >= 3:
            print("ALERT: Repeated failed logins for", username)

    timeline.sort(
        key=lambda item: datetime.strptime(
            item[0], "%Y-%m-%d %H:%M:%S"
        )
    )

    print("\nATTACK TIMELINE")
    print("--------------------")

    report_file = "Reports/attack_timeline.txt"

    with open(report_file, "w") as report:
        report.write("ATTACK TIMELINE REPORT\n")
        report.write("----------------------\n")

        for event_time, event_details in timeline:
            print(event_time, "-", event_details)
            report.write(f"{event_time} - {event_details}\n")

    print("\nTimeline report saved successfully!")

except FileNotFoundError:
    print("Required project file not found!")