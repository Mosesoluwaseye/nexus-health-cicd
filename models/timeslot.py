from datetime import datetime
from typing import Optional
from models.appointments import Appointment

class TimeSlot:
    """Represents a fixed time slot for scheduling appointments."""

    def __init__(self, start_time: datetime, end_time: datetime):
        self.start_time = start_time
        self.end_time = end_time
        self.assigned_to: Optional[Appointment] = None
        self.priority_hold = False
        
    @property
    def is_free(self) -> bool:
        return self.assigned_to is None
    
    def book(self, appointment: "Appointment") -> None:
        """Assigns this slot to an appointment."""
        if not self.is_free:
            raise ValueError("TimeSlot is already booked.")
        
        self.assigned_to = appointment
        appointment.assigned_slot = self

    def free(self) -> None:
        """Frees up the time slot."""
        if self.assigned_to:
            self.assigned_to.assigned_slot = None
        self.assigned_to = None

    def __repr__(self) -> str:
        status = "Free" if self.is_free else f"Booked by {self.assigned_to.patient_name}"
        return f"{self.start_time.time()} - {self.end_time.time()} [{status}]"