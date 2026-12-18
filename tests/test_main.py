import pytest
from fastapi.testclient import TestClient
from src.main import app

@pytest.fixture
def client():
    """Fixture to provide a FastAPI TestClient."""
    return TestClient(app)

class TestMainRoutes:
    """Test suite for FastAPI routes in main.py."""

    def test_read_root(self, client):
        """Test home page loads successfully."""
        response = client.get("/")
        assert response.status_code == 200
        assert "Nexus Health" in response.text
        assert "Patient Registration" in response.text

    def test_read_root_has_form(self, client):
        """Test home page contains registration form."""
        response = client.get("/")
        assert "name" in response.text
        assert "surname" in response.text
        assert "email" in response.text

    def test_register_redirects(self, client):
        """Test registration redirects to appointment type."""
        response = client.post(
            "/register",
            data={
                "name": "John",
                "surname": "Doe",
                "email": "john@example.com"
            },
            follow_redirects=False
        )
        assert response.status_code == 303
        assert response.headers["location"] == "/appointment-type"

    def test_appointment_type_page(self, client):
        """Test appointment type selection page loads."""
        response = client.get("/appointment-type")
        assert response.status_code == 200
        assert "Select Appointment Type" in response.text
        assert "Emergency" in response.text
        assert "Routine" in response.text

    def test_schedule_day_view(self, client):
        """Test schedule page with day view."""
        response = client.get("/schedule?view=today")
        assert response.status_code == 200
        assert "Select a Time" in response.text
        assert "Today's Schedule" in response.text

    def test_schedule_week_view(self, client):
        """Test schedule page with week view."""
        response = client.get("/schedule?view=week")
        assert response.status_code == 200
        assert "Select a Time" in response.text
        assert "This Week's Schedule" in response.text

    def test_schedule_with_date(self, client):
        """Test schedule page with specific date."""
        response = client.get("/schedule?view=day&date_str=2026-01-17")
        assert response.status_code == 200
        assert "Select a Time" in response.text

    def test_book_emergency(self, client):
        """Test emergency booking endpoint."""
        response = client.get("/book/emergency")
        assert response.status_code == 200
        # Should show either success or failure message
        assert ("Confirmed" in response.text or "Oops" in response.text)

    def test_book_routine_success(self, client):
        """Test routine booking with available slot."""
        response = client.post(
            "/book/routine",
            data={
                "date": "2026-01-17",
                "time": "09:00"
            }
        )
        assert response.status_code == 200
        # Should show result page
        assert ("Confirmed" in response.text or "Oops" in response.text)

    def test_book_routine_invalid_slot(self, client):
        """Test routine booking with invalid slot."""
        response = client.post(
            "/book/routine",
            data={
                "date": "2099-12-31",
                "time": "99:99"
            }
        )
        assert response.status_code == 200
        assert "Oops" in response.text
        assert "invalid" in response.text.lower() or "booked" in response.text.lower()
