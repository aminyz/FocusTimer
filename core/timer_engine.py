import time
from datetime import datetime


class TimerEngine:
    def __init__(self, pomodoro_duration=25*60, short_break=5*60):
        self.start_time = None
        self.elapsed = 0
        self.running = False
        self.session_start = None

        # Pomodoro
        self.pomodoro_duration = pomodoro_duration
        self.short_break = short_break
        self.on_break = False

    def start(self):
        if not self.running:
            self.start_time = time.time()
            if not self.session_start:
                self.session_start = datetime.now()
            self.running = True

    def pause(self):
        if self.running:
            self.elapsed += time.time() - self.start_time
            self.running = False

    def reset(self):
        self.start_time = None
        self.elapsed = 0
        self.running = False
        self.session_start = None
        self.on_break = False

    def stop_and_get_session(self):
        if not self.running and self.elapsed == 0:
            return None

        end_time = datetime.now()
        duration = int(self.get_elapsed())

        session = {
            "start": self.session_start,
            "end": end_time,
            "duration": duration
        }

        self.reset()
        return session
    
    def check_pomodoro_complete(self):
        if self.elapsed >= self.pomodoro_duration and not self.on_break:
            self.on_break = True
            self.elapsed = 0
            return "Pomodoro complete! Take a short break."
        elif self.on_break and self.elapsed >= self.short_break:
            self.on_break = False
            self.elapsed = 0
            return "Break over! Back to work."
        return None

    def get_elapsed(self):
        if self.running:
            return self.elapsed + (time.time() - self.start_time)
        return self.elapsed
    
