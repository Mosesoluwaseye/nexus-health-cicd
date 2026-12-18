from typing import List
from models.timeslot import TimeSlot
from models.appointments import Appointment

class Calendar:
    
    """Represent's the doctor's schedule."""

    def __init__(self, slots: List[TimeSlot]):
        self.slots = sorted(slots, key=lambda s: s.start_time)

    def get_free_slots(self) -> List[TimeSlot]:
        """Returns a list of all free time slots."""
        return [slot for slot in self.slots if slot.is_free]
    
    def reserve(self, slot: TimeSlot, appointment: Appointment) -> None:
        """Assigns a time slot to an appointment."""
        slot.book(appointment)
        appointment.confirm()

    def get_schedule(self):
        """Returns a readable schedule."""
        schedule = []
        for slot in self.slots:
            patient = slot.assigned_to.patient_name if slot.assigned_to else "Free"
            schedule.append((slot.start_time, slot.end_time, patient))
        return schedule