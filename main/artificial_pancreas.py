class ArtificialPancreasSystem:
    """A simplified model for data-driven glucose regulation."""

    GLUCOSE_PER_CARB = 0.5       # increase per carb unit
    GLUCOSE_BURN_PER_MIN = 0.3   # decrease per minute of exercise

    def __init__(self, glucose_level, insulin_sensitivity=1.0, target_glucose=100, tolerance=10):
        self.glucose_level = glucose_level
        self.insulin_sensitivity = insulin_sensitivity
        self.target_glucose = target_glucose
        self.tolerance = tolerance
        self.total_insulin_delivered = 0

    def meal(self, carbs: float):
        """Simulate a meal event."""
        if carbs < 0:
            raise ValueError("Carbs cannot be negative")
        self.glucose_level += carbs * self.GLUCOSE_PER_CARB

    def exercise(self, duration: float):
        """Simulate physical activity."""
        if duration < 0:
            raise ValueError("Exercise duration cannot be negative")
        self.glucose_level -= duration * self.GLUCOSE_BURN_PER_MIN
        if self.glucose_level < 50:
            self.glucose_level = 50

    def predict_action(self):
        """Decide what to do based on glucose level."""
        if self.glucose_level > self.target_glucose + self.tolerance:
            # deliver insulin
            excess = self.glucose_level - self.target_glucose
            dose = excess * self.insulin_sensitivity * 0.1
            self.glucose_level -= dose
            self.total_insulin_delivered += dose
            return "deliver_insulin", round(self.glucose_level, 2)

        elif self.glucose_level < self.target_glucose - self.tolerance:
            return "warn_low_glucose", round(self.glucose_level, 2)

        else:
            return "maintain", round(self.glucose_level, 2)
