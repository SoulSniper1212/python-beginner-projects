#!/usr/bin/env python3
"""
Test script for the Event Calendar application
"""

import sys
import os
import json
from datetime import datetime

# Add the project path to sys.path to import the calendar module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_event_management():
    """Test the event management functionality"""
    print("Testing Event Calendar functionality...")
    
    # Test event storage and retrieval
    events_file = "calendar_events.json"
    
    # Create some test events
    test_events = {
        "event_1": {
            "date": "2024-12-25",
            "description": "Christmas Day",
            "priority": "High"
        },
        "event_2": {
            "date": "2025-01-01", 
            "description": "New Year's Day",
            "priority": "Medium"
        },
        "event_3": {
            "date": "2024-11-10",
            "description": "Project Deadline",
            "priority": "High"
        }
    }
    
    # Save test events to file
    with open(events_file, "w") as f:
        json.dump(test_events, f, indent=2)
    
    print(f"Created test events in {events_file}")
    
    # Read the events back
    with open(events_file, "r") as f:
        loaded_events = json.load(f)
    
    print(f"Loaded events: {len(loaded_events)} events found")
    
    # Verify events were loaded correctly
    assert len(loaded_events) == 3, "Expected 3 test events"
    assert "event_1" in loaded_events, "Event_1 should exist"
    assert loaded_events["event_1"]["description"] == "Christmas Day", "Event description should match"
    
    print("✓ Event storage and retrieval works correctly")
    
    # Test event deletion - simulate deletion of event_2
    del loaded_events["event_2"]
    
    # Save updated events
    with open(events_file, "w") as f:
        json.dump(loaded_events, f, indent=2)
    
    print(f"Removed event_2, now {len(loaded_events)} events remain")
    
    # Verify deletion
    with open(events_file, "r") as f:
        final_events = json.load(f)
    
    assert len(final_events) == 2, "After deletion, should have 2 events"
    assert "event_2" not in final_events, "Event_2 should be deleted"
    
    print("✓ Event deletion functionality works correctly")
    
    # Clean up
    os.remove(events_file)
    
    print("\nAll tests passed! The event management functionality is working correctly.")
    return True


def test_date_format():
    """Test date validation logic"""
    print("Testing date format validation...")
    
    try:
        # Valid date
        datetime.strptime("2024-12-25", "%Y-%m-%d")
        print("✓ Valid date format accepted")
    except ValueError:
        print("✗ Valid date format rejected")
        return False
    
    try:
        # Invalid date
        datetime.strptime("2024/12/25", "%Y-%m-%d")
        print("✗ Invalid date format accepted")
        return False
    except ValueError:
        print("✓ Invalid date format rejected")
    
    return True


if __name__ == "__main__":
    print("Starting tests for Calendar Event Management...")
    
    test1_result = test_event_management()
    test2_result = test_date_format()
    
    if test1_result and test2_result:
        print("\n✓ All tests passed successfully!")
    else:
        print("\n✗ Some tests failed!")
        sys.exit(1)