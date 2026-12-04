import csv
from datetime import datetime

print("REAL WINDOWS LOG ANALYSIS")
print("==========================")

log_file = "Logs/failed_login_events.csv"

failed_count = 0
timeline = []
failed_users = {}

try:
    with open(log_file, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            event_id = row["Id"].strip()
            event_time = row["TimeCreated"].strip()
            message = row["Message"]

            if event_id == "4625":
                failed_count += 1

                username = "Unknown"

                if "Account For Which Logon Failed:" in message:
                    section = message.split(
                        "Account For Which Logon Failed:", 1
                    )[1]

                    for line in section.splitlines():
                        if "Account Name:" in line:
                            username = line.split(
                                "Account Name:", 1
                            )[1].strip()
                            break

                failed_users[username] = (
                    failed_users.get(username, 0) + 1
                )

                timeline.append((event_time, username))

    print("\nFAILED LOGIN SUMMARY")
    print("--------------------")
    print("Total failed login events:", failed_count)

    print("\nFAILED LOGIN BY USER")

    for username, count in failed_users.items():
        print(username, ":", count)

    print("\nREAL WINDOWS LOG TIMELINE")

    for event_time, username in timeline:
        print(event_time, "-", username, "- Failed Login")

    with open(
        "Reports/real_windows_investigation_report.txt",
        "w",
        encoding="utf-8"
    ) as report:

        report.write("REAL WINDOWS LOG INVESTIGATION REPORT\n")
        report.write("======================================\n\n")

        report.write(f"Total Failed Login Events: {failed_count}\n\n")

        report.write("FAILED LOGIN BY USER\n")

        for username, count in failed_users.items():
            report.write(f"{username}: {count}\n")

        report.write("\nATTACK TIMELINE\n")

        for event_time, username in timeline:
            report.write(
                f"{event_time} - {username} - Failed Login\n"
            )

    print("\nReal Windows investigation report generated!")

except FileNotFoundError:
    print("CSV file not found. Check the Logs folder.")

except Exception as error:
    print("Error:", error)