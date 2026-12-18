import pytest
from datetime import datetime
from models.calendar import Calendar
from models.timeslot import TimeSlot
from models.appointments import Appointment
from scheduler.scheduler import Scheduler


class TestScheduler:
    """Test suite for the Scheduler class."""

    def create_calendar(self, num_slots=4):
        """Helper to create a calendar with time slots."""
        slots = []
        for i in range(num_slots):
            start = datetime(2026, 1, 17, 9 + i, 0)
            end = datetime(2026, 1, 17, 9 + i, 30)
            slots.append(TimeSlot(start, end))
        return Calendar(slots)

    def test_add_request_routine_success(self):
        """Test adding a routine appointment successfully."""
        calendar = self.create_calendar()
        scheduler = Scheduler(calendar)
        appt = Appointment(patient_name="John", priority="routine")
        
        result = scheduler.add_request(appt)
        
        assert result is True
        assert appt.confirmed is True
        assert appt.assigned_slot is not None

    def test_add_request_emergency_success(self):
        """Test adding an emergency appointment successfully."""
        calendar = self.create_calendar()
        scheduler = Scheduler(calendar)
        appt = Appointment(patient_name="Jane", priority="emergency")
        
        result = scheduler.add_request(appt)
        
        assert result is True
        assert appt.confirmed is True

    def test_add_request_no_slots_available(self):
        """Test adding appointment when no slots available."""
        calendar = self.create_calendar(num_slots=1)
        scheduler = Scheduler(calendar)
        
        appt1 = Appointment(patient_name="First", priority="routine")
        scheduler.add_request(appt1)
        
        appt2 = Appointment(patient_name="Second", priority="routine")
        result = scheduler.add_request(appt2)
        
        assert result is False
        assert appt2.confirmed is False

    def test_emergency_bypasses_priority_hold(self):
        """Test emergency appointments bypass priority_hold slots."""
        calendar = self.create_calendar(num_slots=2)
        calendar.slots[0].priority_hold = True
        
        scheduler = Scheduler(calendar)
        
        routine = Appointment(patient_name="Routine", priority="routine")
        scheduler.add_request(routine)
        assert routine.assigned_slot == calendar.slots[1]
        
        emergency = Appointment(patient_name="Emergency", priority="emergency")
        scheduler.add_request(emergency)
        assert emergency.assigned_slot == calendar.slots[0]

    def test_recalculate_prioritizes_emergency(self):
        """Test recalculate puts emergency appointments first."""
        calendar = self.create_calendar(num_slots=4)
        scheduler = Scheduler(calendar)
        
        routine = Appointment(patient_name="Routine", priority="routine")
        emergency = Appointment(patient_name="Emergency", priority="emergency")
        
        scheduler.add_request(routine)
        scheduler.add_request(emergency)
        
        scheduler.recalculate()
        
        assert calendar.slots[0].assigned_to.patient_name == "Emergency"