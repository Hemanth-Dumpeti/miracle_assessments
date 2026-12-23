
from classifier import classify_ticket


ticket = input("Enter your IT issue: ")

result = classify_ticket(ticket)

if result:

    print("\nTicket Classification Successful!")

else:

    print("\nTicket Classification Failed!")
