
import time
import json
import random
import threading
from pathlib import Path
from datetime import date, datetime

from plyer import notification


# ==========================================
# CONFIGURATION
# ==========================================

DATA_FILE = Path(__file__).parent / "water_data.json"

REMINDER_MESSAGES = [
    "Please drink some water! 💧",
    "Time to hydrate yourself!",
    "Your body needs water. Take a sip!",
    "Stay hydrated and stay healthy!",
    "Don't forget to drink water!",
    "Take a small water break!",
    "Hydration is important. Drink water!",
]


# ==========================================
# WATER TRACKER
# ==========================================

class WaterTracker:

    def __init__(self):
        self.lock = threading.Lock()
        self.data = self.load_data()

    def default_data(self):
        return {
            "date": str(date.today()),
            "glasses": 0,
            "goal": 8
        }

    def load_data(self):
        try:
            if DATA_FILE.exists():
                with open(DATA_FILE, "r") as file:
                    data = json.load(file)

                if data.get("date") == str(date.today()):
                    goal = max(1, int(data.get("goal", 8)))
                    glasses = max(0, int(data.get("glasses", 0)))

                    return {
                        "date": str(date.today()),
                        "glasses": min(glasses, goal),
                        "goal": goal
                    }
        except (OSError, ValueError, TypeError, json.JSONDecodeError):
            pass

        return self.default_data()

    def save_data(self):
        with open(DATA_FILE, "w") as file:
            json.dump(self.data, file, indent=4)

    def check_new_day(self):
        if self.data["date"] != str(date.today()):
            self.data = self.default_data()
            self.save_data()

    def get_data(self):
        with self.lock:
            self.check_new_day()
            return self.data.copy()

    def add_glass(self):
        with self.lock:
            self.check_new_day()
            if self.data["glasses"] >= self.data["goal"]:
                return self.data.copy()
            self.data["glasses"] += 1
            self.save_data()
            return self.data.copy()

    def set_goal(self, goal):
        with self.lock:
            self.check_new_day()
            self.data["goal"] = max(1, int(goal))
            self.data["glasses"] = min(
                self.data["glasses"],
                self.data["goal"]
            )
            self.save_data()
            
    def reset(self):
        with self.lock:
            self.data["glasses"] = 0
            self.save_data()
            return self.data.copy()


# ==========================================
# DESKTOP NOTIFICATIONS
# ==========================================

def send_notification():

    message = random.choice(REMINDER_MESSAGES)

    notification.notify(
        title="Water Reminder 💧",
        message=message,
        app_name="Water Reminder",
        timeout=10
    )


# ==========================================
# REMINDER MANAGER
# ==========================================

class ReminderManager:

    def __init__(self, interval=30):

        self.interval = max(1, int(interval))

        self.active = False
        self.paused = False

        self.condition = threading.Condition()

        self.tracker = WaterTracker()

        self.thread = threading.Thread(
            target=self._reminder_loop,
            daemon=True
        )

        self.thread.start()

    def _reminder_loop(self):

        while True:

            with self.condition:

                while not self.active or self.paused:
                    self.condition.wait()

                current_interval = self.interval

                interrupted = self.condition.wait(
                    timeout=current_interval * 60
                )

                if interrupted:
                    continue

                if not self.active or self.paused:
                    continue

            try:
                send_notification()

            except Exception as error:
                print("Notification Error:", error)

    def start(self):
        with self.condition:
            self.active = True
            self.paused = False
            self.condition.notify_all()

    def stop(self):
        with self.condition:
            self.active = False
            self.paused = False
            self.condition.notify_all()

    def pause(self):
        with self.condition:
            if self.active:
                self.paused = True
                self.condition.notify_all()

    def resume(self):
        with self.condition:
            if self.active:
                self.paused = False
                self.condition.notify_all()

    def set_interval(self, minutes):
        with self.condition:
            self.interval = max(1, int(minutes))
            self.condition.notify_all()

    def get_status(self):

        with self.condition:
            return {
                "active": self.active,
                "paused": self.paused,
                "interval": self.interval
            }

    def get_current_time(self):
        return datetime.now().strftime("%I:%M:%S %p")


# ==========================================
# SINGLE APPLICATION INSTANCE
# ==========================================

reminder_manager = ReminderManager()


def get_manager():
    return reminder_manager
