from datetime import datetime
from typing import Optional

class Appointment:

    """Represents a patient's request for a doctor's appointment before any scheduling decision has been made."""

    def __init__(
            self,
            patient_name: str,
            priority: str,
            desired_time: Optional[datetime] = None
    ):
        self.patient_name = patient_name
        self.priority = priority # 'routine' or 'emergency'
        self.desired_time = desired_time
        self.assigned_slot = None # Will be set after scheduling
        self.confirmed = False

    def confirm(self) -> None:
        """Marks the appointment as confirmed."""
        self.confirmed = True

    def __repr__(self) -> str:
        return (f"Appointment(patient_name={self.patient_name}, "
                f"priority={self.priority}, "
                f"desired_time={self.desired_time}, "
                f"assigned_slot={self.assigned_slot}, "
                f"confirmed={self.confirmed})"
            )

    