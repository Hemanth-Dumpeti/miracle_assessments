from sample_data import tickets


class TicketManager:

    def __init__(self):

        self.tickets = [ticket.copy() for ticket in tickets]

    # Create ticket
    def create_ticket(self, ticket_data):

        for ticket in self.tickets:

            if ticket["ticket_id"] == ticket_data["ticket_id"]:
                return None

        self.tickets.append(ticket_data)

        return ticket_data

    # Retrieve all tickets
    def get_all_tickets(self):

        return self.tickets

    # Retrieve one ticket
    def get_ticket(self, ticket_id):

        for ticket in self.tickets:

            if ticket["ticket_id"] == ticket_id:
                return ticket

        return None

    # Update ticket
    def update_ticket(self, ticket_id, update_data):

        ticket = self.get_ticket(ticket_id)

        if ticket is None:
            return None

        for key, value in update_data.items():

            if value is not None:
                ticket[key] = value

        return ticket