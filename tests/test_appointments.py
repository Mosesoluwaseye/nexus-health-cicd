import pytest
from datetime import datetime
from models.appointments import Appointment


class TestAppointment:
    """Test suite for the Appointment model."""

    def test_init_with_all_params(self):
        """Test creating appointment with all parameters."""
        desired = datetime(2026, 1, 17, 10, 0)
        appt = Appointment(
            patient_name="John Doe",
            priority="emergency",
            desired_time=desired
        )
        
        assert appt.patient_name == "John Doe"
        assert appt.priority == "emergency"
        assert appt.desired_time == desired
        assert appt.assigned_slot is None
        assert appt.confirmed is False

    def test_init_without_desired_time(self):
        """Test creating appointment without desired_time (default None)."""
        appt = Appointment(patient_name="Jane Smith", priority="routine")
        
        assert appt.patient_name == "Jane Smith"
        assert appt.priority == "routine"
        assert appt.desired_time is None

    def test_confirm(self):
        """Test confirming an appointment."""
        appt = Appointment(patient_name="Test Patient", priority="routine")
        assert appt.confirmed is False
        
        appt.confirm()
        assert appt.confirmed is True