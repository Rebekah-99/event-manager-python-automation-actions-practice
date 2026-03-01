# Author: Rebekah Driver
# Description: Assignment 2 - You will create an application that manages events and attendee check-ins.
# Date: March 1, 2026

#Imports
import json
import os

#Loading existing data file if it exists
def load_data():
    if os.path.exists("data.json"):
        # 'r' is read mode - line below is opening and reading the file
        try:
            with open("data.json", "r") as file:
                #returning data from file
                return json.load(file)    
        except json.JSONDecodeError:
            return {"events": []}
    else:
        #returning empty events list if there's no file found above
        return {"events": []}


# Saves data to the file
# (data) parameter is the python dictionary storing everything
def save_data(data):
    # 'w' is write mode - line below will open the file or create it if it doesn't exist
    # and write data into the file
    with open("data.json", "w") as file:
        #should convert python dictionary entry to JSON format for the data and formats things better
        json.dump(data, file, indent=4)

# Create event
def create_event(data):
    #Input for new events
    # data["events"] is a list of all events
    # len() counts how many events exist - like length / size
    # So with line below whenever a new event is added it's added to the # of events also with the + 1 (auto-incrementing it)
    event_id = len(data["events"]) + 1
    name = input("Enter event name: ")
    date = input("Enter event date (YYYY-MM-DD): ")
    #creating the event object 0 / a dictionary entry that contains one event
    event = {
        "id": event_id,
        "name": name,
        "date": date,
        "attendees": []
    }
    #append / the line below will add the new event entry to our list/data
    data["events"].append(event)
    #and save it all
    save_data(data)
    #Letting user know event was created
    print("Event created successfully!")

# Registering attendees
def register_for_event(data):
    #Check for any events available
    if len(data["events"]) == 0:
        #displaying error message if events not found.
        print("No events available. Please create an event before registering.")
        return
    
    #displaying events if available
    print("\nAvailable Events: ")
    #for loop allows us to list all events for user
    for event in data["events"]:
        # f = "formatted string"
        print(f'ID: {event["id"]} | Name: {event["name"]} | Date: {event["date"]}')
    #Asking user for specific event selected by ID
    try:  
        # the int() - converts the string value entered into an int
        event_id = int(input("Enter the EVENT ID you want to register for: "))
    #The above and below lines forces user to select an int value
    except ValueError:
        print("Invalid ID - no event exists by this ID")
        return
    
    #Finding the user selected event
    selected_event = None
    for event in data["events"]:
        if event["id"] == event_id:
            selected_event = event
            break
    if selected_event is None:
        print("No event found by this ID")
        return
    
    #variables needed to register someone
    name_registered = input("Enter your full name: ")
    email_registered = input("Enter a new email address: ")

    #Verifying email doesn't exist already/to avoid double registrations
    for attendee in selected_event["attendees"]:
        if attendee["email"] == email_registered:
            print("This email has already been used to register for the event. Unable to reuse.")
            return

    #creating a dictionary entry for one registration
    attendee = {
        "name" : name_registered,
        "email" : email_registered,
        "checked-in" : False
    }

    selected_event["attendees"].append(attendee)
    
    save_data(data)

    print("Successfully registered for the event!")

#Checking in attendees
def checkin_attendee(data):
    #Check for any events available
    if len(data["events"]) == 0:
        #displaying error message if events not found.
        print("No events available. Please create an event before registering.")
        return
    
    #displaying events if available
    print("\nAvailable Events: ")
    #for loop allows us to list all events for user
    for event in data["events"]:
        # f = "formatted string"
        print(f'ID: {event["id"]} | Name: {event["name"]} | Date: {event["date"]}')
    #Asking user for specific event selected by ID
    try:  
        # the int() - converts the string value entered into an int
        event_id = int(input("Enter the EVENT ID you want to check-in for: "))
    #The above and below lines forces user to select an int value
    except ValueError:
        print("Invalid ID - no event exists by this ID")
        return
    
    #Finding the user selected event
    selected_event = None
    for event in data["events"]:
        if event["id"] == event_id:
            selected_event = event
            break
    if selected_event is None:
        print("No event found by this ID")
        return
    
    #Checks if there are any registered attendees for event
    if len(selected_event["attendees"]) == 0:
        print("No attendees currently registered for the selected event.")
        return
    
    #Showing attendees that are registered for the event
    print("\nRegistered Attendees: ")
    for attendee in selected_event["attendees"]:
        print(f'Name: {attendee["name"]} | Email: {attendee["email"]} | Checked In: {attendee["checked-in"]}')

    #asking for new check-in/attendees email
    email_input = input("Enter the email of the attendee that wants to check-in: ")

    #Finding the attendee registered and checking them i
    for attendee in selected_event["attendees"]:
        if attendee["email"] == email_input:
            if attendee["checked-in"] == True:
                print("Selected attendee has already checked-in for the event.")
                return
            attendee["checked-in"] = True
            save_data(data)
            print("Successfully checked in the attendee!")
            return
    
    print("No attendee was found with that email.")
            
#4. Generating an attendance report that contains:
#g. Event name
#h. Total registered attendees
#i. Total checked-in
#j. List of the checked-in attendees

def print_attendance_report(data):
    #Check for any events available
    if len(data["events"]) == 0:
        #displaying error message if events not found.
        print("No events available. Please create an event before registering.")
        return
    
    #displaying events if available
    print("\nAvailable Events: ")
    #for loop allows us to list all events for user
    for event in data["events"]:
        # f = "formatted string"
        print(f'ID: {event["id"]} | Name: {event["name"]} | Date: {event["date"]}')
    #Asking user for specific event selected by ID
    try:  
        # the int() - converts the string value entered into an int
        event_id = int(input("Enter the EVENT ID you want to generate the report for: "))
    #The above and below lines forces user to select an int value
    except ValueError:
        print("Invalid ID - no event exists by this ID")
        return
    
    #Finding the user selected event
    selected_event = None
    for event in data["events"]:
        if event["id"] == event_id:
            selected_event = event
            break
    if selected_event is None:
        print("No event found by this ID")
        return
    
    #Calculating totals 
    total_registered = len(selected_event["attendees"])
    total_checked_in = 0
    checked_in_list = []

    for attendee in selected_event["attendees"]:
        if attendee["checked-in"]:
            total_checked_in += 1
            checked_in_list.append(attendee["name"])

    #Printing report. Showing the event name, registered attendees, 
    #total checked-in attendees, list of checked-in attendees
    print("\n===== Attendance Report =====")
    print(f'Event Name: {selected_event["name"]}')
    print(f'Total registered attendees {total_registered}')
    print(f'Total Checked-in Attendees: {total_checked_in}')
    print("\nChecked-in Attendees: ")
    
    if len(checked_in_list) == 0:
        print("No one has checked-in yet.")
    else:
        for name in checked_in_list:
            print(f'- {name}.')
    print("=============================")

# Main menu - first screen user sees, for selecting their option according to what they want to do.
def main():
    #Loads existing data or empty list if no data exists
    data = load_data()
    #Listing the options to select from - while True: will ensure the window stays open/looped until selection is made
    while True:
        print("\nEvent Manager")
        print("1. Create Event")
        print("2. Register for the event")
        print("3. Check-in for the event")
        print("4. Print attendance report")
        print("5. Exit")
        #Line below asks the user to select their option / gathers user input
        choice = input("Select option: ")
        #maps out where each selection takes the user
        if choice == "1":
            create_event(data)
        elif choice == "2":
            register_for_event(data)
        elif choice == "3":
            checkin_attendee(data)
        elif choice == "4":
            print_attendance_report(data)
        elif choice == "5":
            print("Goodbye!")
            break
        #ensures the user will see an error message for invalid entries if they select outside the options
        else:
            print("Invalid choice.")

#if file is being run directly - start the program. 
# This line needs to remain at the bottom of the code as Python reads the program from bottom up.
if __name__ == "__main__":
    main()
