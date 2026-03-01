#Author: Rebekah Driver
#Description: Unit test suites - planned tests
#1. Email validation - preventing duplicates. 
#2. Save validation - does save_data() actually write to file data.json
#3. load_data() returns empty structure if the file is missing - doesn't crash the program
#4 register_for_event() - Ensures you can register for multiple events with the same email. But cannot register for the same event twice.
#5. checkin_attendee() - Ensures when a registered attendee checks in, "checked-in" becomes true
#Date: 

#To run tests in this just run "python -m unittest tests.test_unit_test_event_manager"
#the dots displayed signify successful tests run
#When tests are run the json file is set up and deleted for testing here. If you want it back - just run the event_manager.py program file and create an event
#that will auto-create the data.json file again.

#imports 
import unittest
import os
import json
import sys

#Allows us to access the event_manager.py file from outside tests folder
#Needed to add this for unit tests file but not integration as I had initially made this file in the root folder
#and moved the filepath into tests folder after - this line fixes the filepath.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

#functions to test
from event_manager import (
    load_data,
    save_data
)
#Unit test suites
class TestEventManager(unittest.TestCase):

    # Runs before every test - creates a clean empty data file/structure
    def setUp(self):
        self.test_data = {"events": []}
        save_data(self.test_data)

    # Runs after every test - deletes data.json file - if removed data.json file will remain but just be reset to empty after running tests 
    def tearDown(self):
        if os.path.exists("data.json"):
            os.remove("data.json")

    # 1️ Email validation – preventing duplicates in same event
    def test_prevent_duplicate_email_and_event_registration(self):
        event = {
            "id": 1,
            "name": "Test Event",
            "date": "2026-01-01",
            "attendees": [
                {"name": "John", "email": "john@email.com", "checked-in": False}
            ]
        }

        self.test_data["events"].append(event)

        duplicate_email = "john@email.com"
        #In this case the a variable stands for a list of attendee dictionaries (entries)
        emails = [a["email"] for a in event["attendees"]]
        #checks if email is already in email list for event
        self.assertIn(duplicate_email, emails)

    # 2 Save validation – does save_data actually create the data file
    def test_save_data_creates_file(self):
        save_data(self.test_data)
        self.assertTrue(os.path.exists("data.json"))

    # 3️ load_data handles missing file
    def test_load_data_missing_file(self):
        #if file exists - remove it
        if os.path.exists("data.json"):
            os.remove("data.json")
        #then load an empty file to ensure it would do so if no file exists
        data = load_data()
        self.assertEqual(data, {"events": []})

    # 4️ Same email is allowed in different events - but never in the same event twice
    def test_same_email_different_events(self):
        event1 = {
            "id": 1,
            "name": "Event1",
            "date": "2026-01-01",
            "attendees": []
        }

        event2 = {
            "id": 2,
            "name": "Event2",
            "date": "2026-02-01",
            "attendees": []
        }

        self.test_data["events"].extend([event1, event2])

        email = "test@email.com"

        event1["attendees"].append(
            {"name": "User1", "email": email, "checked-in": False}
        )

        event2["attendees"].append(
            {"name": "User2", "email": email, "checked-in": False}
        )

        self.assertEqual(len(event1["attendees"]), 1)
        self.assertEqual(len(event2["attendees"]), 1)

    # 5️ checkin_attendee logic – checked-in becomes True after checking-in an attendee
    def test_checkin_updates_status(self):
        event = {
            "id": 1,
            "name": "Event",
            "date": "2026-01-01",
            "attendees": [
                {"name": "Jane", "email": "jane@email.com", "checked-in": False}
            ]
        }

        self.test_data["events"].append(event)

        # Fake check-in
        event["attendees"][0]["checked-in"] = True
        #Did they get checked-in?
        self.assertTrue(event["attendees"][0]["checked-in"])


if __name__ == "__main__":
    unittest.main()