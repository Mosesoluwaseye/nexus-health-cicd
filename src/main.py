from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse
from datetime import datetime, date
import sys
import os

# Add project root to sys.path to resolve imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from Nexus_scheduler.scheduler import Scheduler
from models.appointments import Appointment

app = FastAPI()

# Setup Templates
templates = Jinja2Templates(directory="NexusUI/templates")

# Scheduler Instance
scheduler = Scheduler()

# In-memory session simulation
session_data = {}

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/register")
async def register(
    name: str = Form(...),
    surname: str = Form(...),
    email: str = Form(...)
):
    session_data['user'] = {
        "name": name,
        "surname": surname,
        "email": email
    }
    return RedirectResponse(url="/appointment-type", status_code=303)

@app.get("/appointment-type", response_class=HTMLResponse)
async def appointment_type(request: Request):
    return templates.TemplateResponse("type_selection.html", {"request": request})

@app.get("/book/emergency")
async def book_emergency(request: Request):
    slot = scheduler.find_emergency_slot()
    if slot:
        success = scheduler.book_slot(slot['date'], slot['time'])
        if success:
             return templates.TemplateResponse("result.html", {
                 "request": request,
                 "message": f"Emergency Appointment Confirmed for {slot['date']} at {slot['time']}",
                 "success": True
             })
    
    return templates.TemplateResponse("result.html", {
        "request": request,
        "message": "No slots available for emergency!",
        "success": False
    })

@app.get("/schedule", response_class=HTMLResponse)
async def view_schedule(request: Request, view: str = "today", date_str: str = None):
    today = date.today().isoformat()
    target_date = date_str if date_str else today
    
    if view == "week":
        slots = scheduler.get_week_slots(target_date)
        # Group by date for easier display
        grouped_slots = {}
        for slot in slots:
            d = slot['date']
            if d not in grouped_slots:
                grouped_slots[d] = []
            grouped_slots[d].append(slot)
            
        return templates.TemplateResponse("schedule.html", {
            "request": request, 
            "slots": grouped_slots, 
            "view": "week",
            "current_date": target_date
        })
    else:
        # Day view
        slots = scheduler.get_slots(target_date)
        is_full = all(s['is_booked'] == 'true' for s in slots) if slots else False
        
        alternative_date = None
        if is_full:
            alternative_date = scheduler.find_next_available_date(target_date)

        return templates.TemplateResponse("schedule.html", {
            "request": request, 
            "slots": slots, 
            "view": "day",
            "current_date": target_date,
            "is_full": is_full,
            "alternative_date": alternative_date
        })

@app.post("/book/routine")
async def book_routine(request: Request, date: str = Form(...), time: str = Form(...)):
    success = scheduler.book_slot(date, time)
    if success:
        return templates.TemplateResponse("result.html", {
            "request": request,
            "message": f"Routine Appointment Confirmed for {date} at {time}",
            "success": True
        })
    else:
         return templates.TemplateResponse("result.html", {
            "request": request,
            "message": "Slot already booked or invalid.",
            "success": False
        })
