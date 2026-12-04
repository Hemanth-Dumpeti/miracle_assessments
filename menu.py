tickets = [
    {
        "ticket_id": "HD-001",
        "requester": "Emily Carter",
        "issue": "Wi-Fi not connecting",
        "category": "Network",
        "status": "Open"
    }
]

def create_ticket():
    print("Create a new ticket")
    requester = input("Enter your name: ")
    issue = input("Describe the issue: ")
    category = input("Enter the category (e.g., Network, Software, Hardware): ")
    if not requester or not issue or not category:
        print("Error: All fields are required.")
        return
    ticket_id = f"HD-{len(tickets) + 1:03d}"
    new_ticket = {
        "ticket_id": ticket_id,
        "requester": requester,
        "issue": issue,
        "category": category,
        "status": "Open"
    }
    tickets.append(new_ticket)
    print(f"Ticket {ticket_id} created successfully.")

def list_tickets():
    print("\nList of Tickets:")
    for ticket in tickets:
        print(f"Ticket ID: {ticket['ticket_id']}")
        print(f"Requester: {ticket['requester']}")
        print(f"Issue: {ticket['issue']}")
        print(f"Category: {ticket['category']}")
        print(f"Status: {ticket['status']}\n")
def find_ticket(ticket_id):
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket
    return None
def update_ticket():
    ticket_id = input("Enter the Ticket ID : ")
    ticket = find_ticket(ticket_id)
    if ticket is None:
        print(f"Ticket {ticket_id} not found.")
        return
    print("\n1. Update requester")
    print("2. Update issue")
    print("3. Update category")
    print("4. Update status")
    choice = input("Enter your choice: ")
    if choice == "1":
        new_requester = input("Enter new requester name: ")
        ticket["requester"] = new_requester
    elif choice == "2":
        new_issue = input("Enter new issue description: ")
        ticket["issue"] = new_issue
    elif choice == "3":
        new_category = input("Enter new category: ")
        ticket["category"] = new_category
    elif choice == "4":
        new_status = input("Enter new status (Open, In Progress, Closed): ")
        if new_status in ["Open", "In Progress", "Closed"]:
            ticket["status"] = new_status
            print(f"Ticket {ticket_id} status updated to {new_status}.")
        else:
            print("Error: Invalid status. Please enter 'Open', 'In Progress', or 'Closed'.")
    else:
        print("Error: Invalid choice.")
    print(f"Ticket {ticket_id} updated successfully.")   
def main():
    while True:
        print("\nIT Helpdesk Ticket Manager")
        print("1. Create a new ticket")
        print("2. List all tickets")
        print("3. Update a ticket")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            create_ticket()
        elif choice == "2":
            list_tickets()
        elif choice == "3":
            update_ticket()
        elif choice == "4":
            print("Exiting the Ticket Manager.")
            break
        else:
            print("Error: Invalid choice. Please try again.")
main()                  