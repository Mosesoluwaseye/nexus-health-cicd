import pytest
import os
import tempfile
import shutil
from datetime import datetime, date
from Nexus_scheduler.scheduler import Scheduler


class TestNexusScheduler:
    """Test suite for the CSV-based Nexus Scheduler."""

    @pytest.fixture
    def temp_data_dir(self):
        """Create a temporary directory with test CSV data."""
        temp_dir = tempfile.mkdtemp()
        data_dir = os.path.join(temp_dir, 'data')
        os.makedirs(data_dir)

        csv_path = os.path.join(data_dir, 'doctor_schedule.csv')
        with open(csv_path, 'w', newline="") as f:
            f.write("date,time,is_booked\n")
            f.write("2026-01-17,09:00,false\n")
            f.write("2026-01-17,09:30,false\n")
            f.write("2026-01-17,10:00,true\n")
            f.write("2026-01-17,10:30,false\n")
            f.write("2026-01-18,09:00,false\n")
            f.write("2026-01-18,09:30,true\n")
            f.write("2026-01-18,10:00,false\n")

        yield temp_dir, csv_path
        shutil.rmtree(temp_dir)

    @pytest.fixture
    def scheduler_with_temp(self, temp_data_dir, monkeypatch):
        """Create scheduler with temporary data file."""
        temp_dir, csv_path = temp_data_dir

        import Nexus_scheduler.scheduler as sched_module
        monkeypatch.setattr(sched_module, 'DATA_FILE', csv_path)

        return Scheduler()

    def test_load_slots(self, scheduler_with_temp):
        """Test loading slots from CSV."""
        scheduler = scheduler_with_temp
        assert len(scheduler.slots) == 7

    def test_get_slots_by_date(self, scheduler_with_temp):
        """Test getting slots for a specific date."""
        scheduler = scheduler_with_temp
        slots = scheduler.get_slots("2026-01-17")

        assert len(slots) == 4
        assert all(s['date'] == "2026-01-17" for s in slots)

    def test_get_week_slots(self, scheduler_with_temp):
        """Test getting slots for a week."""
        scheduler = scheduler_with_temp
        slots = scheduler.get_week_slots("2026-01-17")

        assert len(slots) == 7

    def test_book_slot_success(self, scheduler_with_temp):
        """Test successfully booking a free slot."""
        scheduler = scheduler_with_temp

        result = scheduler.book_slot("2026-01-17", "09:00")
        assert result is True

        slots = scheduler.get_slots("2026-01-17")
        booked_slot = next(s for s in slots if s['time'] == "09:00")
        assert booked_slot['is_booked'] == 'true'

    def test_book_slot_already_booked(self, scheduler_with_temp):
        """Test booking an already booked slot fails."""
        scheduler = scheduler_with_temp

        result = scheduler.book_slot("2026-01-17", "10:00")
        assert result is False

    def test_find_next_available_date(self, scheduler_with_temp):
        """Test finding next available date."""
        scheduler = scheduler_with_temp

        for slot in scheduler.slots:
            if slot['date'] == "2026-01-17":
                slot['is_booked'] = 'true'

        result = scheduler.find_next_available_date("2026-01-17")
        assert result == "2026-01-18"






