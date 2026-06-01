import json
import os
import random
from datetime import datetime, date, timedelta
from config import meter_json


class SmartMeter:

    def __init__(self, state_file=meter_json):
        self.state_file = state_file
        self.today_date = datetime.now().date()
        self.month = datetime.now().month
        self.year = datetime.now().year
        self.hourly_units = 0
        self.month_units = 0
        self.today_units = 0
        self.current_slab = "1-100"
        self.current_rate = 13.48
        self.today_bill = 0
        self.month_bill = 0
        
        # Format: {month: (avg_consumption, avg_temp, avg_humidity)}
        self.seasonal_patterns = {
            1: (7.88, 16.56, 74.82), 2: (5.51, 14.31, 74.43), 3: (5.73, 14.50, 71.92),
            4: (8.55, 17.19, 67.89), 5: (13.21, 21.63, 62.37), 6: (18.60, 26.77, 58.26),
            7: (23.29, 31.22, 55.42), 8: (25.91, 33.73, 55.78), 9: (25.65, 33.45, 58.11),
            10: (22.76, 30.73, 62.72), 11: (18.05, 26.24, 67.80), 12: (12.52, 20.98, 71.84)
        }

        self.load_state()

    def get_peak_hours(self, month):
        if month in [12, 1, 2]:
            return (17, 21)
        elif month in [3, 4, 5]:
            return (18, 22)
        elif month in [6, 7, 8]:
            return (19, 23)
        return (18, 22)

    def is_peak_hour(self, now):
        start, end = self.get_peak_hours(now.month)
        return start <= now.hour < end

    def generate_units(self, now):
        avg_daily_cons, _, _ = self.seasonal_patterns.get(now.month, (15.0, 25.0, 60.0))
        # Convert daily average to an approximate hourly baseline
        hourly_base = avg_daily_cons / 24
        
        multiplier = 1.8 if self.is_peak_hour(now) else 0.7
        variation = random.uniform(0.8, 1.2)
        
        return round(hourly_base * multiplier * variation, 2)

    def generate_environmental_data(self, now):
        _, avg_temp, avg_hum = self.seasonal_patterns.get(now.month, (15.0, 25.0, 60.0))
        # Add slight random fluctuation for realism
        current_temp = round(avg_temp + random.uniform(-2.0, 2.0), 2)
        current_hum = round(avg_hum + random.uniform(-5.0, 5.0), 2)
        return current_temp, current_hum

    # -------------------
    # slab finder
    # -------------------
    def get_rate(self, units):
        if units <= 100:
            return "1-100", 13.48
        elif units <= 200:
            return "101-200", 18.95
        elif units <= 300:
            return "201-300", 22.14
        elif units <= 400:
            return "301-400", 25.53
        elif units <= 500:
            return "401-500", 27.74
        elif units <= 600:
            return "501-600", 29.16
        elif units <= 700:
            return "601-700", 30.30
        else:
            return "700+", 35.22

    # -------------------
    # add new consumption
    # -------------------
    def add_units(self, units, now=None):

        self.check_rollover(now)

        self.month_units += units
        self.today_units += units
        self.hourly_units = units
        self.current_slab, self.current_rate = self.get_rate(self.month_units)

        self.save_state(now)

    # -------------------
    # billing helpers
    # -------------------
    def get_bill(self):
        return self.get_month_bill()

    def get_month_bill(self):
        return round(self.month_units * self.current_rate, 2)

    def get_today_bill(self):
        return round(self.today_units * self.current_rate, 2)

    def get_today_units(self):
        return round(self.today_units, 2)

    def get_month_units(self):
        return round(self.month_units, 2)

    # -------------------
    # metric row data for saving and debugging
    # -------------------
    def build_meter_row(self, now):
        now = now or datetime.now()
        temp, hum = self.generate_environmental_data(now)
        return {
            "date": now.date().isoformat(),
            "time": now.strftime("%H:%M"),
            "month": now.month,
            "year": now.year,
            "temp": temp,
            "humidity": hum,
            "hourly_units": self.hourly_units,
            "today_units": self.get_today_units(),
            "month_units": self.get_month_units(),
            "peak": self.is_peak_hour(now),
            "current_slab": self.current_slab,
            "current_rate": self.current_rate,
            "today_bill": self.get_today_bill(),
            "month_bill": self.get_month_bill(),
        }

    # -------------------
    # rollover reset
    # -------------------
    def check_rollover(self, now=None):
        now = now or datetime.now()

        if now.year != self.year or now.month != self.month:
            self.month_units = 0
            self.today_units = 0
            self.current_slab, self.current_rate = self.get_rate(0)
            self.month = now.month
            self.year = now.year
            self.today_date = now.date()
        elif now.date() != self.today_date:
            self.today_units = 0
            self.today_date = now.date()

    # -------------------
    # save state
    # -------------------
    def save_state(self, now):

        now = now or datetime.now()
        os.makedirs("data", exist_ok=True)

        data = self.build_meter_row(now)

        with open(self.state_file, "w") as f:
            json.dump(data, f, indent=4)

    # -------------------
    # load state
    # -------------------
    def load_state(self):
        if not os.path.exists(self.state_file) or os.path.getsize(self.state_file) == 0:
            return

        with open(self.state_file, "r") as f:
            data = json.load(f)

        self.today_bill = data.get("today_bill", 0)
        self.month_bill = data.get("month_bill", 0)
        self.month_units = data.get("month_units", 0)
        self.today_units = data.get("today_units", 0)
        self.hourly_units = data.get("hourly_units", 0)
        self.current_rate = data.get("current_rate", 13.48)
        self.current_slab = data.get("current_slab", "1-100")
        self.month = data.get("month", datetime.now().month)
        self.year = data.get("year", datetime.now().year)

        today_date = data.get("today_date")
        if today_date:
            try:
                self.today_date = date.fromisoformat(today_date)
            except ValueError:
                self.today_date = datetime.now().date()
        else:
            # Try to parse from the date field in JSON
            date_str = data.get("date")
            if date_str:
                try:
                    self.today_date = date.fromisoformat(date_str)
                except ValueError:
                    self.today_date = datetime.now().date()
            else:
                self.today_date = datetime.now().date()

        # Use the loaded date/time for rollover check, not the current real time
        # This prevents month/day resets when resuming simulations with different real dates
        date_str = data.get("date")
        time_str = data.get("time")
        
        if date_str and time_str:
            try:
                datetime_str = f"{date_str} {time_str}"
                loaded_datetime = datetime.fromisoformat(datetime_str)
                self.check_rollover(loaded_datetime)
            except ValueError:
                pass
        else:
            # If no date/time in JSON, don't call check_rollover
            # as it would incorrectly compare against real time
            pass

    # -------------------
    # start/resume simulation
    # -------------------
    def start(self, startover=False, jump_hours=1):

        if startover:
            # Reset meter state and start from current time
            self.__init__(self.state_file)
            return datetime.now()
        
        # Try to load from saved state
        if not os.path.exists(self.state_file) or os.path.getsize(self.state_file) == 0:
            return datetime.now()

        with open(self.state_file, "r") as f:
            data = json.load(f)

        # Parse the date and time from JSON
        date_str = data.get("date")
        time_str = data.get("time")
        
        if date_str and time_str:
            try:
                datetime_str = f"{date_str} {time_str}"
                date_time = datetime.fromisoformat(datetime_str)
                next_day = date_time + timedelta(hours=jump_hours)

                return next_day
            
            except ValueError:
                return datetime.now()
        
        return datetime.now()

    def simulate(self, startover=False, jump_hours=1):

        simulated_now = self.start(startover=startover, jump_hours=jump_hours)
        
        while True:
            # Generate and record consumption
            units = self.generate_units(simulated_now)
            self.add_units(units, simulated_now)
            
            # Build row and yield
            row = self.build_meter_row(simulated_now)
            yield row
            
            # Advance time by jump_hours
            simulated_now += timedelta(hours=jump_hours)
