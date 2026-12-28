# Import required libraries
from tkinter import *
import datetime
import time
import winsound
from threading import Thread

# Create main window
root = Tk()
root.title("Alarm Clock")
root.geometry("400x200")

# Global flag to control alarm loop
alarm_active = False


def start_alarm():
    """Start alarm in a separate thread"""
    t = Thread(target=alarm)
    t.daemon = True
    t.start()


def alarm():
    """Alarm logic"""
    global alarm_active
    alarm_active = True

    while alarm_active:
        # Get selected time
        set_alarm_time = f"{hour.get()}:{minute.get()}:{second.get()}"

        # Get current system time
        current_time = datetime.datetime.now().strftime("%H:%M:%S")

        print("Current:", current_time, "Alarm:", set_alarm_time)

        # Compare times
        if current_time == set_alarm_time:
            print("⏰ Time to Wake up!")
            winsound.PlaySound("sound.wav", winsound.SND_ASYNC)
            alarm_active = False  # stop alarm

        time.sleep(1)


# ---------------- UI ---------------- #

Label(root, text="Alarm Clock", font=("Helvetica", 20, "bold"), fg="red").pack(pady=10)
Label(root, text="Set Time", font=("Helvetica", 15)).pack()

frame = Frame(root)
frame.pack()

# Hour dropdown (00–23)
hour = StringVar(root)
hours = [f"{i:02d}" for i in range(24)]
hour.set(hours[0])
OptionMenu(frame, hour, *hours).pack(side="left")

# Minute dropdown (00–59)
minute = StringVar(root)
minutes = [f"{i:02d}" for i in range(60)]
minute.set(minutes[0])
OptionMenu(frame, minute, *minutes).pack(side="left")

# Second dropdown (00–59)
second = StringVar(root)
seconds = [f"{i:02d}" for i in range(60)]
second.set(seconds[0])
OptionMenu(frame, second, *seconds).pack(side="left")

# Button
Button(root, text="Set Alarm", font=("Helvetica", 15), command=start_alarm).pack(pady=20)

# Run application
root.mainloop()
