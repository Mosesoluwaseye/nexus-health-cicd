import pytest
from datetime import datetime
from models.calendar import Calendar
from models.timeslot import TimeSlot
from models.appointments import Appointment


class TestCalendar:
    """Test suite for the Calendar model."""

    def create_slots(self):
        """Helper to create a list of time slots."""
        return [
            TimeSlot(datetime(2026, 1, 17, 9, 0), datetime(2026, 1, 17, 9, 30)),
            TimeSlot(datetime(2026, 1, 17, 9, 30), datetime(2026, 1, 17, 10, 0)),
            TimeSlot(datetime(2026, 1, 17, 10, 0), datetime(2026, 1, 17, 10, 30)),
            TimeSlot(datetime(2026, 1, 17, 10, 30), datetime(2026, 1, 17, 11, 0)),
        ]

    def test_init_sorts_slots(self):
        """Test that Calendar sorts slots by start_time."""
        slots = [
            TimeSlot(datetime(2026, 1, 17, 11, 0), datetime(2026, 1, 17, 11, 30)),
            TimeSlot(datetime(2026, 1, 17, 9, 0), datetime(2026, 1, 17, 9, 30)),
            TimeSlot(datetime(2026, 1, 17, 10, 0), datetime(2026, 1, 17, 10, 30)),
        ]
        calendar = Calendar(slots)
        
        assert calendar.slots[0].start_time == datetime(2026, 1, 17, 9, 0)
        assert calendar.slots[1].start_time == datetime(2026, 1, 17, 10, 0)
        assert calendar.slots[2].start_time == datetime(2026, 1, 17, 11, 0)

    def test_get_free_slots_all_free(self):
        """Test get_free_slots when all slots are free."""
        slots = self.create_slots()
        calendar = Calendar(slots)
        
        free = calendar.get_free_slots()
        assert len(free) == 4

    def test_get_free_slots_some_booked(self):
        """Test get_free_slots with some slots booked."""
        slots = self.create_slots()
        calendar = Calendar(slots)
        
        appt1 = Appointment(patient_name="A", priority="routine")
        appt2 = Appointment(patient_name="B", priority="routine")
        slots[0].book(appt1)
        slots[2].book(appt2)
        
        free = calendar.get_free_slots()
        assert len(free) == 2

    def test_reserve(self):
        """Test reserve assigns slot and confirms appointment."""
        slots = self.create_slots()
        calendar = Calendar(slots)
        appt = Appointment(patient_name="John", priority="emergency")
        
        calendar.reserve(slots[0], appt)
        
        assert slots[0].assigned_to == appt
        assert appt.assigned_slot == slots[0]
        assert appt.confirmed is True