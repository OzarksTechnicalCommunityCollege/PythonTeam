from datetime import datetime


class FinePolicy:
    def __init__(self, daily_rate=0.50, max_fine=25.00):
        self.daily_rate = daily_rate
        self.max_fine = max_fine

    def calculate_fine(self, due_date, return_date):
        if return_date <= due_date:
            return 0.0

        days_late = (return_date - due_date).days
        fine = days_late * self.daily_rate

        return min(fine, self.max_fine)