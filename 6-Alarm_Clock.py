# imports and global variables
import tkinter as tk
from datetime import datetime
from tkinter import messagebox

alarm_time = None

# GUI
window = tk.Tk()
window.title("Alarm Clock")
window.minsize(width=400, height=300)
window.geometry("800x600")

# show time function
def show_current_time():
    current_time = datetime.now()
    time_label.configure(text=current_time.strftime("%H: %M: %S"))
    window.after(1000, show_current_time)
    compare_alarm_time(current_time)



# set alarm function
def set_alarm():
    global alarm_time
    current_time = datetime.now()
    alarm_time = current_time.replace(hour=int(hour_alarm_entry.get()),
                    minute=int(minute_alarm_entry.get()),
                    second=0, microsecond=0)
    latest_alarm_label.configure(
        text=f"Your upcoming alarm is on {alarm_time.strftime("%H: %M")}")




# compare time and alarm function
def compare_alarm_time(current_time):
    global alarm_time
    if alarm_time is not None and current_time >= alarm_time:
        messagebox.showinfo(title="ALARM!", message="Alarm Message!")
        alarm_time = None

# GUI
time_label = tk.Label(window, text=show_current_time, font=("Tahoma",80))
time_label.pack()

hour_alarm_label = tk.Label(window, text="Hour").pack()
hour_alarm_entry = tk.Entry(window, borderwidth=10, width=15)
hour_alarm_entry.pack()

minute_alarm_label = tk.Label(window, text="Minute").pack()
minute_alarm_entry = tk.Entry(window, borderwidth=10, width=15)
minute_alarm_entry.pack()

latest_alarm_label = tk.Label(window, text="No Alarm",
                               border=True, borderwidth=30,
                               font="Tahoma")
latest_alarm_label.pack()

set_alarm_button = tk.Button(window, text="Alarm", command=set_alarm,
                              width=30, height=3,
                              background="Gray", font=("Tahoma", 10))
set_alarm_button.pack()

# main
show_current_time()
window.mainloop()