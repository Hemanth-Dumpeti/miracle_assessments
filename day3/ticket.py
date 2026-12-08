class Ticket:

    def __init__(self, ticket_id, requester, issue, category, status):
        self.ticket_id = ticket_id
        self.requester = requester
        self.issue = issue
        self.category = category
        self.status = status
ticket1 = Ticket(
    "HD-001",
    "Emily Carter",
    "Wi-Fi not connecting",
    "Network",
    "Open"
)

print(ticket1.ticket_id)       
