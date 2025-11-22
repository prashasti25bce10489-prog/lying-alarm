
from datetime import datetime
from config import time

def current_time_str():
    """Returns current time in the configured format"""
    return datetime.now().strftime(time)

def parse_time(timestr):
    """Convert 'HH:MM' string to a datetime object for today"""
    today = datetime.now().date()
    return datetime.strptime(f"{today} {timestr}", "%Y-%m-%d " + time)

def wait(seconds):
    """Simple wrapper for time.sleep"""
    import time
    time.sleep(seconds)