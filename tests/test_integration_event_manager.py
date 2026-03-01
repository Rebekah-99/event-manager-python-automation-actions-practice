#Author: Rebekah Driver
#Description: Integration test suites - planned test.
#1. Register attendee - checks that it's stored correctly - retrieved data later in the expected order
#2. Register and check-in - checks that report reflects correct values
#3. Full workflow test from: create event - register - check-in - report - ensuring everything works together as it should.
#Date: 

#To run tests in this just run "python -m unittest tests.test_integration_event_manager"
#the dots displayed signify successful tests run
#When tests are run the json file is set up and deleted for testing here. If you want it back - just run the event_manager.py program file and create an event
#that will auto-create the data.json file again.

import unittest
import os
import json

from event_manager import load_data, save_data

class TestEventManagerIntegration(unittest.TestCase):

    # Runs before each test – ensure clean and empty file to start
    def setUp(self):
        self.test_data = {"events": []}
        save_data(self.test_data)

    # Runs after each test – clean up file / deletes data.json
    def tearDown(self):
        if os.path.exists("data.json"):
            os.remove("data.json")

    # 1️ Register attendee - stored correctly - retrieved later in the expected order
    def test_register_attendee_process(self):
        # Create an event
        event = {"id": 1, "name": "Event A", "date": "2026-03-01", "attendees": []}
        self.test_data["events"].append(event)
        save_data(self.test_data)

        # Register an attendee for the event
        attendee = {"name": "Alice", "email": "alice@email.com", "checked-in": False}
        self.test_data["events"][0]["attendees"].append(attendee)
        save_data(self.test_data)

        # Load data back to verify it was added/is found in the right spot
        loaded_data = load_data()
        self.assertEqual(len(loaded_data["events"][0]["attendees"]), 1)
        self.assertEqual(loaded_data["events"][0]["attendees"][0]["email"], "alice@email.com")

    # 2️ Register and check-in - report reflects correct values
    def test_register_checkin_report(self):
        # Create an event
        event = {"id": 1, "name": "Event B", "date": "2026-03-02", "attendees": []}
        self.test_data["events"].append(event)

        # Register the attendees
        attendee1 = {"name": "Bob", "email": "bob@email.com", "checked-in": False}
        attendee2 = {"name": "Carol", "email": "carol@email.com", "checked-in": False}
        event["attendees"].extend([attendee1, attendee2])

        # Check-in one of the attendees - "Bob"
        event["attendees"][0]["checked-in"] = True
        
        # Saving and loading the data added above to test
        save_data(self.test_data)
        loaded_data = load_data()

        # Verifying everything
        total_registered = len(loaded_data["events"][0]["attendees"])
        total_checked_in = sum(1 for a in loaded_data["events"][0]["attendees"] if a["checked-in"])

        self.assertEqual(total_registered, 2)
        self.assertEqual(total_checked_in, 1)
        self.assertTrue(loaded_data["events"][0]["attendees"][0]["checked-in"])

    # 3️ Full workflow: create event - register - check-in - report
    def test_full_workflow(self):
        # Create an event
        event = {"id": 1, "name": "Full Workflow Event", "date": "2026-03-03", "attendees": []}
        self.test_data["events"].append(event)

        # Register the attendees
        attendees = [
            {"name": "Dave", "email": "dave@email.com", "checked-in": False},
            {"name": "Eve", "email": "eve@email.com", "checked-in": False}
        ]

        # .extend allows us to add multiple dictionaries at once as multiple elements.
        event["attendees"].extend(attendees)

        # Check-in one of the attendees - "Eve"
        event["attendees"][1]["checked-in"] = True

        # Saving all data from above
        save_data(self.test_data)

        # Loading the saved data and generating the report variables
        loaded_data = load_data()
        selected_event = loaded_data["events"][0]

        total_registered = len(selected_event["attendees"])
        total_checked_in = sum(1 for a in selected_event["attendees"] if a["checked-in"])
        checked_in_names = [a["name"] for a in selected_event["attendees"] if a["checked-in"]]

        # Assertions
        self.assertEqual(total_registered, 2)
        self.assertEqual(total_checked_in, 1)
        self.assertIn("Eve", checked_in_names)
        self.assertNotIn("Dave", checked_in_names)


if __name__ == "__main__":
    unittest.main()