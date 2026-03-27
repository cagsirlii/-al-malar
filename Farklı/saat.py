from tkinter import Label, Tk
import time

app_window = Tk()
app_window.title("Dijital Saat")
app_window.geometry("230x140")
app_window.resizable(1, 1)
app_window.configure(bg="black")

text_font = ("Boulder", 36, 'bold')
background = "Black"
foreground = "White"

# Saat Etiketi
label = Label(app_window, font=text_font, bg=background, fg=foreground)
label.grid(row=0, column=1, padx=10, pady=10)

# Tarih Etiketi
date_label = Label(app_window, font=("Boulder", 20), bg=background, fg=foreground)
date_label.grid(row=1, column=1, padx=10, pady=10)

def digital_clock():
    time_live = time.strftime("%H:%M:%S")
    label.config(text=time_live)

    date_info = time.strftime("%d %B %Y")  # Örn: 04 July 2025
    date_label.config(text=date_info)

    label.after(200, digital_clock)  # Doğru kullanım: parantezsiz

digital_clock()
app_window.mainloop()
