# Doctor's Appointment Scheduler - Nexus Health

A full-stack appointment scheduling system that manages doctor's appointments with priority handling for emergency cases. Built with a FastAPI web interface and a modular scheduling backend.

## Overview

Nexus Health is an intelligent appointment scheduling solution for managing doctor's appointments. It provides both a modern web interface for patient registration and appointment booking, and a robust backend scheduling engine that prioritizes emergency cases over routine appointments. The system manages time slots via CSV data and supports multiple viewing options for scheduling.

## Project Structure

```
repo-14/
├── models/                    # Core data models
│   ├── appointments.py       # Appointment class with priority handling
│   ├── calendar.py           # Calendar management (optional)
│   └── timeslot.py           # TimeSlot class (optional)
├── Nexus_scheduler/          # Production scheduler with CSV backend
│   ├── scheduler.py          # Main scheduler engine
│   └── data/
│       └── doctor_schedule.csv  # Schedule data storage
├── scheduler/                # Legacy scheduler module
│   └── scheduler.py
├── NexusUI/                  # Web interface
│   └── templates/
│       ├── base.html         # Base template with styling
│       ├── index.html        # Patient registration page
│       ├── type_selection.html # Appointment type selection
│       ├── schedule.html      # Schedule view
│       └── result.html        # Booking confirmation
├── src/                      # Application entry point
│   └── main.py              # FastAPI application
├── tests/                    # Unit tests
│   ├── test_appointments.py
│   ├── test_calendar.py
│   ├── test_main.py
│   ├── test_scheduler.py
│   ├── test_timeslot.py
│   └── tests_nexus_scheduler.py
├── requirements.txt          # Python dependencies
└── pytest.ini               # Test configuration
```

## Components

### Core Models (`models/`)

- **`Appointment`** (`appointments.py`): Represents a patient's appointment request
  - Properties: patient name, priority level (routine/emergency), desired time
  - Methods: confirm appointments, retrieve appointment details

- **`TimeSlot`** (`timeslot.py`): Represents a fixed time slot
  - Properties: start time, end time, booking status
  
- **`Calendar`** (`calendar.py`): Manages the doctor's overall schedule
  - Methods: reserve slots, retrieve free slots, generate schedules

### Nexus Scheduler (`Nexus_scheduler/`)

- **`Scheduler`** (`scheduler.py`): Production scheduling engine with CSV backend
  - Loads/saves appointment slots from `doctor_schedule.csv`
  - Methods:
    - `get_slots()`: Retrieve slots for a specific date
    - `get_week_slots()`: Get 7-day view
    - `book_slot()`: Book an appointment
    - `find_emergency_slot()`: Find next available emergency slot
    - `find_next_available_date()`: Find alternative date if full

### Web Interface (`NexusUI/`)

Built with FastAPI and Jinja2 templates. Provides:
- Patient registration form
- Appointment type selection (routine/emergency)
- Day and week schedule views
- Real-time slot availability
- Alternative date suggestions when schedules are full

### API Endpoints (`src/main.py`)

- `GET /` - Patient registration page
- `POST /register` - Register patient details
- `GET /appointment-type` - Select appointment type
- `GET /book/emergency` - Book emergency appointment
- `POST /book/routine` - Book routine appointment
- `GET /schedule` - View schedule (supports day/week view with optional date parameter)

## Installation

### Requirements
- Python 3.7 or higher

### Setup

1. Clone or download the repository:
   ```bash
   cd repo-14
   ```

2. Install dependencies:
   ```bash
   python3 -m pip install -r requirements.txt
   ```

## Running the Application

### Start the Web Server
```bash
python3 -m uvicorn src.main:app --reload
```

The application will be available at: `http://localhost:8000`

The `--reload` flag enables auto-reload during development. For production, omit this flag.

### Run Tests
```bash
pytest
```

For detailed test output:
```bash
pytest -v
```

With coverage report:
```bash
pytest --cov
```

## Usage

### Web Interface

1. **Registration**: Navigate to `http://localhost:8000/` and enter patient details
2. **Select Appointment Type**: Choose between routine or emergency
3. **Book Appointment**: 
   - For emergency: System auto-finds the next available slot
   - For routine: View available slots and select a time
4. **View Schedule**: Access `/schedule` to see doctor's schedule

### Programmatic Usage

```python
from datetime import datetime
from models.appointments import Appointment

# Create an appointment request
appt = Appointment(
    patient_name="John Doe",
    priority="routine",  # or "emergency"
    desired_time=datetime(2026, 1, 20, 9, 0)
)

# Confirm appointment
appt.confirm()
print(appt)
```

## Key Features

- **Priority-based Scheduling**: Emergency appointments get reserved slots ahead of routine appointments
- **CSV Data Persistence**: Schedule data stored in `doctor_schedule.csv`
- **Flexible Viewing**: Support for both day and week schedule views
- **Alternative Dates**: Automatically suggests next available date if requested date is full
- **Responsive Web UI**: Modern glass-morphism design for patient-facing interface
- **RESTful API**: Clean endpoints for appointment management

## Data Format

Schedule data is stored in CSV format with columns:
- `date` (YYYY-MM-DD format)
- `time` (HH:MM format)
- `is_booked` (true/false)

## LLM Influence
We used an LLM to brainstorm project structures. It suggested a database-first approach, but we adapted this into a CSV-based file system to prioritize simplicity and project portability for this specific phase of development.

## LLM Adaptation:
An early AI suggestion used string-based date comparisons. We improved this by strictly using Python `datetime` objects throughout the pipeline to prevent logic errors during month-end or year-end transitions.

## Verification and LLM Collaboration

The project was developed in an iterative cycle aided by AI feedback:

- **Initial boilerplate**:
  LLMs provided the FastAPI routing structure and basic CSS glassmorphism styles.

- **Test Generation**:
  We used AI to generate the initial structure for `pytest` fixtures.

- **Improvements**:

    1. Dependency Handling:
     We manually resolved conflicts between `FastAPI` and `httpx` for integration testing.

    2. Warning Management:
     We configured `pytest.ini` to suppress third-party deprecation warnings, ensuring a clean CI-style output.

    3. UI Polish:
     We personally refined the "Alternative Date" logic to look 30 days ahead rather than just the next day.

