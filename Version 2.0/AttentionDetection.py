import tkinter as tk
from tkinter import messagebox
import asyncio
from pathlib import Path
import time
from desktop_notifier import DesktopNotifier
import webbrowser

BACKGROUND = "#262a3a"
SURFACE = "#363c50"
ACCENT = "#89b4fa"
TEXT = "#ffffff"
INPUT_FILE = Path("inputs.txt")
SESSION_SECONDS = 30 * 60

# Records each user input into a text file
def record(text):
    with INPUT_FILE.open("a", encoding="utf-8") as file:
        file.write(text + "\n")

# Empties the input file upon a new session or loop repeat
def restart():
    INPUT_FILE.write_text("", encoding="utf-8")



class AssignmentReminderWithTimer:
    

    def __init__(self, root):
        self.root = root
        self.root.title("Assignment Reminder")
        self.root.configure(bg=BACKGROUND)
        self.root.geometry("500x450")
        self.root.minsize(600, 600)

        try:
            self.root.iconphoto(False, tk.PhotoImage(file="icon.png"))
        except tk.TclError:
            pass

        self.remaining = SESSION_SECONDS
        self.deadline = 0.0
        self.running = False
        self.unproductive = False
        self.timer_job = None
        self.alert_enabled = tk.BooleanVar(value=True)
        self.loop_enabled = tk.BooleanVar(value=False)
        self.notifier = DesktopNotifier(app_name="Assignment Reminder")
        self.duration_seconds = tk.StringVar(value=str(SESSION_SECONDS))

        content = tk.Frame(root, bg=BACKGROUND, padx=32, pady=24)
        content.pack(fill="both", expand=True)


        heading = tk.Label(
            content,
            text="Assignment Reminder",
            bg=BACKGROUND,
            fg=TEXT,
            font=("TkDefaultFont", 22, "bold"),
        )
        heading.pack(pady=(0, 16))

        timer_panel = tk.Frame(
            content,
            bg=SURFACE,
            highlightbackground="#4c546c",
            highlightthickness=1,
            padx=18,
            pady=18,
        )
        timer_panel.pack(fill="both", expand=True)

        self.time_display = tk.Label(
            timer_panel,
            text="30:00",
            bg=SURFACE,
            fg=TEXT,
            font=("TkDefaultFont", 56, "bold"),
        )
        self.time_display.pack(pady=(8, 12))

        self.duration_controls = tk.Frame(timer_panel, bg=SURFACE)
        self.duration_controls.pack(pady=(0, 8))
        self.time_input = tk.Label(
            self.duration_controls,
            text="Session length (seconds):",
            bg=SURFACE,
            fg=TEXT,
        ).pack(side="left", padx=(0, 8))
        self.duration_entry = tk.Entry(
            self.duration_controls,
            textvariable=self.duration_seconds,
            width=5,
            justify="center",
        )
        self.duration_entry.pack(side="left")

        self.loop_toggle = tk.Checkbutton(
            timer_panel,
            text="Loop timer",
            variable=self.loop_enabled,
            bg=SURFACE,
            fg=TEXT,
            selectcolor=SURFACE,
            activebackground=SURFACE,
            activeforeground=TEXT,
        )
        self.loop_toggle.pack(pady=(0, 8))

        self.timer_status = tk.Label(
            timer_panel,
            text="Ready for a focus session.",
            bg=SURFACE,
            fg=TEXT,
            font=("TkDefaultFont", 14),
        )
        self.timer_status.pack()

        buttons = tk.Frame(timer_panel, bg=SURFACE)
        buttons.pack(pady=(12, 0))

        self.start_button = tk.Button(
            buttons,
            text="Start",
            command=self.start_timer,
            bg=ACCENT,
            fg=BACKGROUND,
            activebackground=ACCENT,
            font=("TkDefaultFont", 14, "bold"),
            padx=22,
            pady=10,
        )
        self.start_button.pack(side="left", padx=(0, 8))

        self.pause_button = tk.Button(
            buttons,
            text="Pause",
            command=self.pause_or_resume,
            fg=TEXT,
            bg=SURFACE,
            activebackground="#4c546c",
            activeforeground=TEXT,
            font=("TkDefaultFont", 14, "bold"),
            padx=22,
            pady=10,
        )
        self.pause_button.pack(side="left")

        reminder_panel = tk.Frame(content, bg=BACKGROUND)
        reminder_panel.pack(fill="x", pady=(16, 0))

        reminder_label = tk.Label(
            reminder_panel,
            text="Insert a URL or a task to be reminded of when the timer ends:",
            bg=BACKGROUND,
            fg=TEXT,
            font=("TkDefaultFont", 14, "bold"),
            anchor="w",
        )
        reminder_label.pack(fill="x")

        self.input = tk.Entry(
            reminder_panel,
            font=("TkDefaultFont", 14),
            highlightthickness=1,
            highlightbackground="#646c84",
        )
        self.input.pack(fill="x", pady=(8, 8), ipady=7)

        
    
        options = tk.Frame(reminder_panel, bg=BACKGROUND)
        options.pack(fill="x")

        self.reminder_toggle = tk.Checkbutton(
            options,
            text="Alert when time is up",
            variable=self.alert_enabled,
            command=self.update_reminder_status,
            bg=BACKGROUND,
            fg=TEXT,
            selectcolor=BACKGROUND,
            activebackground=BACKGROUND,
            activeforeground=TEXT,
        )
        self.reminder_toggle.pack(side="left")

        self.reminder_status = tk.Label(
            options,
            text="Alert enabled",
            bg=BACKGROUND,
            fg=ACCENT,
        )
        self.reminder_status.pack(side="right")

        self.root.protocol("WM_DELETE_WINDOW", self.close_window)
        self.root.bind_all("<KeyPress>", self.record_key_input)

    def update_reminder_status(self):
        self.reminder_status.config(
            text="Alert enabled" if self.alert_enabled.get() else "Alert disabled"
        )

    def open_url(self):
                url = self.input.get()
                links = [
                    "www.",
                    "https",
                    ".com",
                ]
                for strings in links:
                    if (strings in url): 
                        webbrowser.open(url)
                        break
                
                    
    def record_key_input(self, event):
        if self.running:
            arrow_keys = {
                "Up": "up",
                "Down": "down",
                "Left": "left",
                "Right": "right",
            }
            key = arrow_keys.get(event.keysym, event.char.lower())
            if key:
                record(key)
            else:
                record(event.char.lower())

    def get_duration_seconds(self):
        try:
            seconds = int(self.duration_seconds.get().strip())
            if seconds < 1:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid session length",
                "Enter a whole number of seconds greater than zero.",
                parent=self.root,
            )
            self.duration_entry.focus_set()
            return None

        return seconds

    def update_duration_controls(self):
        if self.running:
            self.duration_controls.pack_forget()
        else:
            self.duration_controls.pack(pady=(0, 8), before=self.timer_status)

    def start_timer(self):
        seconds = self.get_duration_seconds()
        if seconds is None:
            return

        restart()
        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None
        self.session_seconds = seconds
        self.remaining = seconds
        self.deadline = time.monotonic() + self.remaining
        self.running = True
        self.update_duration_controls()
        self.timer_status.config(text="Focus time remaining")
        self.start_button.config(text="Restart", command=self.restart_timer)
        self.pause_button.config(text="Pause", state=tk.NORMAL)
        self.update_timer_display()

    def restart_timer(self):
        seconds = self.get_duration_seconds()
        if seconds is None:
            return

        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        self.remaining = seconds
        self.deadline = 0.0
        self.running = False
        self.update_duration_controls()
        minutes, remaining_seconds = divmod(seconds, 60)
        self.time_display.config(text=f"{minutes:02d}:{remaining_seconds:02d}")
        self.timer_status.config(text="Paused. Press Start to begin.")
        self.start_button.config(text="Start", command=self.start_timer)
        self.pause_button.config(text="Resume", state=tk.DISABLED)

    def pause_or_resume(self):
        if self.running:
            self.remaining = max(0, self.deadline - time.monotonic())
            self.running = False
            self.update_duration_controls()
            self.timer_status.config(text="Paused")
            self.pause_button.config(text="Resume")
            self.update_timer_display()
            if self.timer_job is not None:
                self.root.after_cancel(self.timer_job)
                self.timer_job = None
        elif self.remaining > 0:
            self.deadline = time.monotonic() + self.remaining
            self.running = True
            self.update_duration_controls()
            self.timer_status.config(text="Focus time remaining")
            self.pause_button.config(text="Pause")
            self.update_timer_display()
        else:
            self.timer_status.config(
                text="Press Start to begin a session."
            )

    def update_timer_display(self):
        if self.running:
            self.remaining = max(0, self.deadline - time.monotonic())
            if self.remaining <= 0:
                self.running = False
                self.timer_job = None
                self.update_duration_controls()
                self.time_display.config(text="00:00")
                self.timer_status.config(text="Session complete")
                self.pause_button.config(text="Pause")

                if self.alert_enabled.get():
                    task = self.input.get().strip()
                    message = (
                        "Your focus session is complete."
                        if not task
                        else task
                    )
                    self.detect_game_inputs()
                    if (len(self.input.get()) != 0):
                        self.open_url()
                    if self.unproductive:
                        message = "Stop Playing Around"
                        self.unproductive == False
                    asyncio.run(
                        self.notifier.send(
                            title="Assignment Reminder",
                            message=message,
                            )
                        )
                if self.loop_enabled.get():
                    self.remaining = self.session_seconds
                    self.deadline = time.monotonic() + self.remaining
                    self.running = True
                    restart()
                    self.update_duration_controls()
                    self.timer_status.config(text="Focus time remaining")
                    self.update_timer_display()
                return

        seconds_left = int(self.remaining + 0.999)
        minutes, seconds = divmod(seconds_left, 60)
        self.time_display.config(text=f"{minutes:02d}:{seconds:02d}")

        if self.running:
            self.timer_job = self.root.after(200, self.update_timer_display)

    def detect_game_inputs(self):
        sus_inputs = {"w", "a", "s", "d", "up", "down", "left", "right","j","k"}
        sus_count = 0
        file_size = 0
        for line in INPUT_FILE.read_text(encoding="utf-8").splitlines():
            if line in sus_inputs:
                sus_count += 1
            file_size += 1
        print(sus_count)
        print(file_size)
        if sus_count > (file_size / 1.5):
            self.unproductive = True
            

    def warning(self,title, message):
        root = tk.Tk()
        root.withdraw()
        messagebox.showwarning(
            title,
            message
        )
        root.destroy()


    def close_window(self):
        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
        self.root.destroy()


if __name__ == "__main__":
    restart()
    root = tk.Tk()
    AssignmentReminderWithTimer(root)
    root.mainloop()