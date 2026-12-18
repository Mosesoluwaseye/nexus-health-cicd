import pytest
from datetime import datetime
from models.timeslot import TimeSlot
from models.appointments import Appointment


class TestTimeSlot:
    """Test suite for the TimeSlot model."""

    def test_init(self):
        """Test TimeSlot initialization."""
        start = datetime(2026, 1, 17, 9, 0)
        end = datetime(2026, 1, 17, 9, 30)
        slot = TimeSlot(start, end)

        assert slot.start_time == start
        assert slot.end_time == end
        assert slot.assigned_to is None
        assert slot.priority_hold is False

    def test_is_free_initially(self):
        """Test that new slot is free."""
        slot = TimeSlot(
            datetime(2026, 1, 17, 10, 0),
            datetime(2026, 1, 17, 10, 30)
        )
        assert slot.is_free is True

    def test_book_assigns_appointment(self):
        """Test booking assigns appointment to slot."""
        slot = TimeSlot(
            datetime(2026, 1, 17, 11, 0),
            datetime(2026, 1, 17, 11, 30)
        )
        appt = Appointment(patient_name="Jane", priority="emergency")
        slot.book(appt)

        assert slot.assigned_to == appt
        assert appt.assigned_slot == slot

    def test_book_raises_when_already_booked(self):
        """Test booking already booked slot raises error."""
        slot = TimeSlot(
            datetime(2026, 1, 17, 12, 0),
            datetime(2026, 1, 17, 12, 30)
        )
        appt1 = Appointment(patient_name="First", priority="routine")
        appt2 = Appointment(patient_name="Second", priority="routine")

        slot.book(appt1)

        with pytest.raises(ValueError, match="already booked"):
            slot.book(appt2)

    def test_free_releases_slot(self):
        """Test freeing a slot releases it."""
        slot = TimeSlot(
            datetime(2026, 1, 17, 13, 0),
            datetime(2026, 1, 17, 13, 30)
        )
        appt = Appointment(patient_name="Test", priority="routine")
        slot.book(appt)

        assert slot.is_free is False

        slot.free()

        assert slot.is_free is True
        assert slot.assigned_to is None
        assert appt.assigned_slot is None