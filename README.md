# Event Manager program: 
## Summary:
### A simple Python console application to manage events, register attendees, check them in, and generate completed attendance reports for every event. Data is stored locally in a data.json file.

## Program flow
- Create events (with unique ID, name and date)
- Register attendees (unique email per event)
- Check-in registered attendees
- Generate an attendance report that shows:
    - Event name
    - Total registered attendees
    - Total checked-in attendees
    - List of checked-in attendees

## Tests included
- Unit Testing, integration testing, and CI (GitHub Actions)

## Requirements
- Python 3.10+
- No external dependencies

## How to run the program:
1 - Clone the repository:
2 - "python event_manager.py" - run this in terminal.
3 - On screen menu in terminal will offer you all options from there.

## How to run the tests:
### *Important to note that all tests will set up and tear down a temporary data.json file automatically. If you want this back you can run the program file itself and create an event.*
## Unit Tests 
- Run in terminal: "python -m unittest tests.test_unit_test_event_manager" 
## Integration Tests
- Run in terminal: "python -m unittest tests.test_integration_event_manager" 
## Run All Tests (simultaneously)
- Run in terminal: "python -m unittest discover tests"

## Project Structure:
```
event_manager.py
tests/
    test_unit_test_event_manager.py
    test_integration_event_manager.py
README.md
.gitignore
```

## Continuous Integration
-The project includes a GitHub Actions workflow that will automatically run all tests on every push and pull request. The workflow will fail if any test fails.
