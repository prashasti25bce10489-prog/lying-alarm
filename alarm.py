# alarm.py
import csv
import os
from datetime import datetime, timedelta
from config import time, snoozecsv, timeformat

class Alarm:
    """
    Simple alarm that can be 'snoozed'. This module logs snooze events and
    provides simple simulation helpers.
    """
    def __init__(self, alarm_time_str: str, snooze_minutes: int = 10):
        """
        alarm_time_str: "HH:MM:SS" or "HH:MM"
        snooze_minutes: minutes to postpone when snooze is pressed
        """
        self.alarm_time_str = alarm_time_str
        self.snooze_minutes = int(snooze_minutes)
        self.snooze_count = 0
        self.ensure_csv()

    def ensure_csv(self):
        if not os.path.exists(snoozecsv):
            with open(snoozecsv, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["timestamp", "action", "alarm_time", "snooze_count", "note"])

    def current_time_str(self):
        return datetime.now().strftime(time)

    def current_datetime_str(self):
        return datetime.now().strftime(timeformat)

    def log_event(self, action: str, alarm_time: str = None, note: str = ""):
        ts = self.current_datetime_str()
        with open(snoozecsv, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([ts, action, alarm_time or self.alarm_time_str, self.snooze_count, note])

    def press_snooze(self, note: str = ""):
        """User pressed snooze now: increment count, log, and compute next alarm time"""
        self.snooze_count += 1
        self.log_event("snooze_pressed", note=note)
        # compute next alarm time (for info only)
        next_time = datetime.now() + timedelta(minutes=self.snooze_minutes)
        return next_time.strftime(time)

    def dismiss(self, note: str = ""):
        """User dismissed the alarm (stop). Log and reset."""
        self.log_event("dismiss", note=note)
        self.snooze_count = 0

    # Simulation helper: feed snooze presses at specific datetimes
    def simulate_snoozes(self, snooze_times):
        """
        snooze_times: list of datetime strings in DATETIME_FORMAT or list of datetime objects.
        This will append events to CSV marking snooze at those times with incremental counts.
        """
        for t in snooze_times:
            if isinstance(t, datetime):
                ts_str = t.strftime(timeformat)
            else:
                ts_str = str(t)
            # append raw event row (simulate)
            with open(snoozecsv, "a", newline="") as f:
                writer = csv.writer(f)
                # do not change self.snooze_count, keep a special "simulated" action
                writer.writerow([ts_str, "snooze_simulated", self.alarm_time_str, "", "simulated"])