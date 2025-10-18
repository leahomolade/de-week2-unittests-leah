import pytest
from main.artificial_pancreas import ArtificialPancreasSystem

@pytest.fixture
def system():
    return ArtificialPancreasSystem(100)

def test_glucose_increases_after_meal(system):
    old = system.glucose_level
    system.meal(40)
    assert system.glucose_level > old

def test_glucose_decreases_after_exercise(system):
    system.glucose_level = 120
    old = system.glucose_level
    system.exercise(30)
    assert system.glucose_level < old

def test_glucose_never_below_min(system):
    system.glucose_level = 90
    system.exercise(300)
    assert system.glucose_level >= 50

def test_correct_action_high_glucose(system):
    system.glucose_level = 130
    action, level = system.predict_action()
    assert action == "deliver_insulin"

def test_correct_action_low_glucose(system):
    system.glucose_level = 80
    action, level = system.predict_action()
    assert action == "warn_low_glucose"

def test_correct_action_stable(system):
    system.glucose_level = 105
    action, level = system.predict_action()
    assert action == "maintain"

def test_total_insulin_tracking(system):
    system.glucose_level = 140
    system.predict_action()
    assert system.total_insulin_delivered > 0

def test_invalid_meal_input(system):
    with pytest.raises(ValueError):
        system.meal(-10)

def test_invalid_exercise_input(system):
    with pytest.raises(ValueError):
        system.exercise(-5)
