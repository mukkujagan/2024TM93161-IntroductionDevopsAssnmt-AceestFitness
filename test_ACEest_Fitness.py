import pytest
import tkinter as tk
from ACEest_Fitness import FitnessTrackerApp

@pytest.fixture
def app():
    root = tk.Tk()
    root.withdraw()  # Hide the main window during tests
    app = FitnessTrackerApp(root)
    yield app
    root.destroy()

def test_add_workout_success(app):
    app.workout_entry.insert(0, "Running")
    app.duration_entry.insert(0, "30")
    app.add_workout()
    assert len(app.workouts) == 1
    assert app.workouts[0]["workout"] == "Running"
    assert app.workouts[0]["duration"] == 30

def test_add_workout_missing_fields(app):
    app.workout_entry.delete(0, tk.END)
    app.duration_entry.delete(0, tk.END)
    app.add_workout()
    assert len(app.workouts) == 0

def test_add_workout_invalid_duration(app):
    app.workout_entry.insert(0, "Cycling")
    app.duration_entry.insert(0, "abc")
    app.add_workout()
    assert len(app.workouts) == 0

def test_view_workouts_empty(app):
    # Should not raise any error
    app.view_workouts()

def test_view_workouts_with_entries(app):
    app.workouts.append({"workout": "Swimming", "duration": 45})
    app.view_workouts()