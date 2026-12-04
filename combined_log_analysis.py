import csv

log_file = "Logs/all_login_events.csv"

successful = 0
failed = 0
timeline = []

try:
    with open(log_file, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            event_id = row["Id"].strip()
            event_time = row["TimeCreated"].strip()

            if event_id == "4624":
                successful += 1
                event_name = "Successful Login"

            elif event_id == "4625":
                failed += 1
                event_name = "Failed Login"

            else:
                continue

            timeline.append((event_time, event_name, event_id))

    timeline.sort()

    print("COMBINED WINDOWS LOGIN ANALYSIS")
    print("--------------------------------")
    print("Successful Logins:", successful)
    print("Failed Logins:", failed)

    print("\nLOGIN EVENT TIMELINE")

    for event in timeline:
        print(event[0], "-", event[1], "- Event ID:", event[2])

    with open(
        "Reports/combined_login_report.txt",
        "w",
        encoding="utf-8"
    ) as report:

        report.write("COMBINED WINDOWS LOGIN INVESTIGATION\n")
        report.write("------------------------------------\n")
        report.write(f"Successful Logins: {successful}\n")
        report.write(f"Failed Logins: {failed}\n\n")
        report.write("LOGIN TIMELINE\n")

        for event in timeline:
            report.write(
                f"{event[0]} - {event[1]} - Event ID: {event[2]}\n"
            )

    print("\nReport generated successfully!")

except FileNotFoundError:
    print("CSV file not found. Check the Logs folder.")

except Exception as error:
    print("Error:", error)