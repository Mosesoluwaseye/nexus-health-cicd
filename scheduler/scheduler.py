from models.calendar import Calendar
from models.timeslot import TimeSlot
from models.appointments import Appointment

class Scheduler:

    """Encapsulates the logic for scheduling appointments into available time slots."""

    def __init__(self, calendar: Calendar):
        self.calendar = calendar

    def add_request(self, appointment: Appointment) -> bool:
        """Attempts to schedule an appointment based on its priority and desired time.

        Returns True if successfully scheduled, False otherwise.
        """
        slot = self._find_next_free(
            emergency=(appointment.priority == "emergency")
        )

        if slot is None:
            return False
        
        self.calendar.reserve(slot, appointment)
        return True
    
    def recalculate(self) -> None:
        """Clears all current bookings and reschedules all appointments."""
        appointments = []

        for slot in self.calendar.slots:
            if not slot.is_free:
                appointments.append(slot.assigned_to)
                slot.free()

        # Emergency appointments first
        appointments.sort(
            key=lambda appt: 0 if appt.priority == "emergency" else 1
        )

        for appointment in appointments:
            self.add_request(appointment)
        
    def _find_next_free(self, emergency: bool) -> TimeSlot | None:
        """Finds the next available time slot, prioritizing emergencies."""
        for slot in self.calendar.slots:
            if slot.is_free:
                if slot.priority_hold and not emergency:
                    continue
                return slot
        return None