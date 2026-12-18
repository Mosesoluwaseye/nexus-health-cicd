import csv
import os
from datetime import datetime, timedelta
from typing import List, Optional, Dict

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'doctor_schedule.csv')

class Scheduler:
    def __init__(self):
        self.slots = []
        self.load_slots()

    def load_slots(self):
        self.slots = []
        if os.path.exists(DATA_FILE):
             with open(DATA_FILE, mode='r', encoding='utf-8-sig') as file:
                 reader = csv.DictReader(file)
                 for row in reader:
                     self.slots.append(row)

    def save_slots(self):
        with open(DATA_FILE, mode='w', newline='') as file:
            fieldnames = ['date', 'time', 'is_booked']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.slots)

    def get_slots(self, date_str: Optional[str] = None):
        if not date_str:
            return self.slots
        return [slot for slot in self.slots if slot['date'] == date_str]

    def get_week_slots(self, start_date_str: str):
        # valid for 7 days from start_date
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
        end_date = start_date + timedelta(days=6)
        
        week_slots = []
        for slot in self.slots:
            slot_date = datetime.strptime(slot['date'], "%Y-%m-%d").date()
            if start_date <= slot_date <= end_date:
                week_slots.append(slot)
        return week_slots

    def book_slot(self, date_str, time_str):
        for slot in self.slots:
            if slot['date'] == date_str and slot['time'] == time_str:
                if slot['is_booked'] == 'true':
                    return False # Already booked
                slot['is_booked'] = 'true'
                self.save_slots()
                return True
        return False

    def find_next_available_date(self, start_date_str):
        """Finds the next date after start_date_str that has at least one free slot."""
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
        # Look ahead up to 30 days
        for i in range(1, 31):
            check_date = start_date + timedelta(days=i)
            check_date_str = check_date.isoformat()
            
            # Check if this date has any 'false' is_booked status
            slots_for_day = [s for s in self.slots if s['date'] == check_date_str]
            if any(s['is_booked'] == 'false' for s in slots_for_day):
                return check_date_str
        return None

    def find_emergency_slot(self):
        # Find closest free slot from NOW
        now = datetime.now()
        
        # Sort slots by date and time
        sorted_slots = sorted(self.slots, key=lambda x: (x['date'], x['time']))
        
        for slot in sorted_slots:
            slot_dt = datetime.strptime(f"{slot['date']} {slot['time']}", "%Y-%m-%d %H:%M")
            
            # Must be in the future and not booked
            if slot_dt > now and slot['is_booked'] == 'false':
                 return slot
        return None