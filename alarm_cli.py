
from alarm import Alarm
from datetime import datetime

def print_menu():
    print("\n=== Lying Alarm (Snooze Tracker) ===")
    print("1. Press snooze now")
    print("2. Dismiss alarm")
    print("3. Show current time")
    print("4. Simulate snooze events (test)")
    print("5. Exit")

def run_cli():
    alarm_time = input("Set alarm time (HH:MM or HH:MM:SS) [just for record]: ").strip() or "07:00:00"
    snooze_min = input("Snooze minutes (default 10): ").strip()
    snooze_min = int(snooze_min) if snooze_min else 10
    a = Alarm(alarm_time, snooze_min)
    print("Alarm created. CSV log file:", a.ensure_csv.__self__ if hasattr(a.ensure_csv, '__self__') else "(created)")

    while True:
        print_menu()
        ch = input("Choose: ").strip()
        if ch == "1":
            note = input("Note (optional): ").strip()
            next_t = a.press_snooze(note=note)
            print(f"Snoozed. Next alarm approx at {next_t}. Snooze count:", a.snooze_count)
        elif ch == "2":
            note = input("Dismiss note (optional): ").strip()
            a.dismiss(note=note)
            print("Alarm dismissed, snooze count reset.")
        elif ch == "3":
            print("Current time:", a.current_time_str())
        elif ch == "4":
            # quick demo: simulate 3 snoozes now and subsequent minutes
            now = datetime.now()
            sims = [now, now.replace(minute=(now.minute+1)%60), now.replace(minute=(now.minute+2)%60)]
            a.simulate_snoozes(sims)
            print("Simulated 3 snooze events written to CSV.")
        elif ch == "5":
            print("Bye.")
            break
        else:
            print("Unknown choice.")

if __name__ == "__main__":
    run_cli()