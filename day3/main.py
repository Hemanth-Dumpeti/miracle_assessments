
import csv
import json
from pathlib import Path
from ticket import Ticket

base_folder = Path(__file__).resolve().parent

csv_file = base_folder / "data" / "historical_tickets.csv"
json_file = base_folder / "output" / "tickets.json"

tickets = []

with open(csv_file, "r", newline="", encoding="utf-8-sig") as file:

    lines = (line for line in file if line.strip())

    reader = csv.DictReader(lines)

    for row in reader:

        ticket = Ticket(
            row["ticket_id"],
            row["requester"],
            row["issue"],
            row["category"],
            row["status"]
        )
        tickets.append(ticket)
print("Total tickets processed:", len(tickets))
ticket_records = []
for ticket in tickets:
    ticket_data = {
        "ticket_id": ticket.ticket_id,
        "requester": ticket.requester,
        "issue": ticket.issue,
        "category": ticket.category,
        "status": ticket.status
    }
    ticket_records.append(ticket_data)
with open(json_file, "w", encoding="utf-8") as file:
    json.dump(ticket_records, file, indent=4)
print("\nJSON export completed successfully!")
print("Exported records:", len(ticket_records))
print("JSON file location:", json_file)
print("\nDATA VALIDATION ")                                              #DataValidation
required_fields = [
    "ticket_id",
    "requester",
    "issue",
    "category",
    "status"
]
valid_categories = ["Network", "Hardware", "Software", "Access"]
valid_statuses = ["Open", "In Progress", "Resolved", "Closed"]
missing_fields = []
invalid_records = []
mismatched_records = []
for index, ticket in enumerate(ticket_records):
    for field in required_fields:
        if field not in ticket or not str(ticket[field]).strip():
            missing_fields.append(
                f"Record {index + 1}: {field}"
            )
    if ticket.get("category") not in valid_categories:
        invalid_records.append(
            f"Record {index + 1}: Invalid category"
        )
    if ticket.get("status") not in valid_statuses:
        invalid_records.append(
            f"Record {index + 1}: Invalid status"
        )
with open(csv_file, "r", newline="", encoding="utf-8-sig") as file:

    lines = (line for line in file if line.strip())

    reader = csv.DictReader(lines)
    source_records = list(reader)
for index, (source, exported) in enumerate(
    zip(source_records, ticket_records)
):
    for field in required_fields:

        if source.get(field) != exported.get(field):
            mismatched_records.append(
                f"Record {index + 1}: {field}"
            )

print("Total CSV records:", len(source_records))
print("Total JSON records:", len(ticket_records))
print("Missing fields:", missing_fields)
print("Invalid records:", invalid_records)
print("Mismatches:", mismatched_records)

if len(source_records) != len(ticket_records):
    print("Record count mismatch detected!")

elif not missing_fields and not invalid_records and not mismatched_records:
    print("\nAll records validated successfully!")
else:
    print("\nValidation completed with issues.")
