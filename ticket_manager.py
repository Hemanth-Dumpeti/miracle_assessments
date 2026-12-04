print("IT HELPDESK TICKET MANAGER")
tickets=[
    {
        "Ticket ID": "INC001",
        "Requester":  "Emily",
        "Issue description":"Laptop not connecting to Wi-Fi",
        "Category": "Network",
        "Status": "Open"
    },
    {
        "Ticket ID": "INC002",
        "Requester":  " James",
        "Issue description":"Email application not responding",
        "Category": "Software",
        "Status": "In Progress"
    },
    {
        "Ticket ID": "INC003",
        "Requester":  "Sarah",
        "Issue description":"Password reset requested",
        "Category": "Access ",
        "Status": " Closed"
    }
]
for ticket in tickets:
    print("\nTicket ID:", ticket["Ticket ID"])
    print("Requester:", ticket["Requester"])
    print("Issue:", ticket["Issue description"])
    print("Category:", ticket["Category"])
    print("Status:", ticket["Status"])

