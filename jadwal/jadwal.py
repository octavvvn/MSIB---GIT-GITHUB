import tkinter as tk
import math
import time

class Clock:
    def __init__(self, root):
        self.root = root
        self.root.title("Jam Analog dengan Jadwal")
        
        # Ukuran kanvas
        self.canvas = tk.Canvas(root, width=400, height=400, bg='white')
        self.canvas.pack()

        # Membuat lingkaran untuk jam
        self.canvas.create_oval(50, 50, 350, 350, outline='black', width=2)

        # Menambahkan angka jam
        for i in range(1, 13):
            angle = math.radians(i * 30 - 90)
            x = 200 + 130 * math.cos(angle)
            y = 200 + 130 * math.sin(angle)
            self.canvas.create_text(x, y, text=str(i), font=("Arial", 16, "bold"))

        # Menambahkan jarum jam, menit, dan detik
        self.hour_hand = self.canvas.create_line(200, 200, 200, 120, width=6, fill='black')
        self.minute_hand = self.canvas.create_line(200, 200, 200, 100, width=4, fill='blue')
        self.second_hand = self.canvas.create_line(200, 200, 200, 80, width=2, fill='red')

        # Jadwal (contoh)
        self.schedule = {
            "09:00": "Meeting",
            "12:00": "Lunch",
            "15:00": "Workout",
            "18:00": "Dinner",
            "21:00": "Movie"
        }

        # Menambahkan penanda acara
        self.draw_schedule()

        # Memperbarui waktu setiap detik
        self.update_clock()

    def draw_schedule(self):
        for time, event in self.schedule.items():
            hour, minute = map(int, time.split(":"))
            angle = math.radians((hour % 12) * 30 + (minute / 60) * 30 - 90)
            x = 200 + 100 * math.cos(angle)
            y = 200 + 100 * math.sin(angle)
            self.canvas.create_oval(x-10, y-10, x+10, y+10, fill="red")
            self.canvas.create_text(x, y-20, text=event, font=("Arial", 10))

    def update_clock(self):
        # Mendapatkan waktu saat ini
        now = time.localtime()
        hour = now.tm_hour % 12
        minute = now.tm_min
        second = now.tm_sec

        # Menghitung sudut untuk setiap jarum
        second_angle = math.radians(second * 6 - 90)
        minute_angle = math.radians(minute * 6 - 90)
        hour_angle = math.radians((hour * 30) + (minute / 2) - 90)

        # Menggerakkan jarum detik
        self.canvas.coords(self.second_hand, 200, 200, 
                           200 + 120 * math.cos(second_angle), 
                           200 + 120 * math.sin(second_angle))

        # Menggerakkan jarum menit
        self.canvas.coords(self.minute_hand, 200, 200, 
                           200 + 100 * math.cos(minute_angle), 
                           200 + 100 * math.sin(minute_angle))

        # Menggerakkan jarum jam
        self.canvas.coords(self.hour_hand, 200, 200, 
                           200 + 80 * math.cos(hour_angle), 
                           200 + 80 * math.sin(hour_angle))

        # Memperbarui setiap 1000ms (1 detik)
        self.root.after(1000, self.update_clock)

root = tk.Tk()
clock = Clock(root)
root.mainloop()
