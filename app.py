import tkinter as tk
from pathlib import Path
from datetime import datetime
import json
import math
import time
import sys

ROOT = Path(__file__).resolve().parent
DATA = Path.home() / '.little_pomodoro.json'

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Little Pomodoro')
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        self.root.configure(bg='#17232a')
        x = self.root.winfo_screenwidth() - 160
        y = self.root.winfo_screenheight() - 100
        self.root.geometry(f'140x48+{x}+{y}')
        self.expanded = False
        self.panel = 'timer'
        self.entries = {}
        self.error = ''
        self.settings = {'focus': 25, 'break': 5, 'timer': 10, 'history': []}
        try:
            self.settings.update(json.loads(DATA.read_text(encoding='utf-8')))
        except (OSError, ValueError, TypeError):
            pass
        self.mode = 'timer' if len(sys.argv) > 1 and sys.argv[1] == 'timer' else 'focus'
        self.running = False
        self.remaining = self.settings[self.mode] * 60
        self.total = self.remaining
        self.deadline = 0
        self.scene_start = time.monotonic()
        self.frames = [[tk.PhotoImage(file=str(ROOT / 'assets' / f'{i}_{j}.png')) for j in range(11)] for i in range(len(list((ROOT / 'assets').glob('*_0.png'))))]
        self.canvas = tk.Canvas(self.root, width=340, height=220, highlightthickness=0, bg='#17232a')
        self.canvas.pack(fill='both', expand=True)
        self.canvas.bind('<ButtonPress-1>', self.down)
        self.canvas.bind('<B1-Motion>', self.drag)
        self.canvas.bind('<ButtonRelease-1>', self.click)
        self.canvas.bind('<Button-3>', self.context_menu)
        if sys.platform == 'win32':
            self.root.attributes('-transparentcolor', '#010203')
            self.canvas.configure(bg='#010203')
        if len(sys.argv) > 1:
            self.toggle()
        self.tick()
        self.root.mainloop()

    def save(self):
        try:
            DATA.write_text(json.dumps(self.settings, indent=2), encoding='utf-8')
        except OSError:
            pass

    def down(self, event):
        self.origin = (event.x_root, event.y_root, self.root.winfo_x(), self.root.winfo_y())
        self.moved = False

    def drag(self, event):
        dx, dy = event.x_root - self.origin[0], event.y_root - self.origin[1]
        if abs(dx) + abs(dy) > 3:
            self.moved = True
            self.root.geometry(f'+{self.origin[2]+dx}+{self.origin[3]+dy}')

    def context_menu(self, event):
        menu = tk.Menu(self.root, tearoff=False)
        menu.add_command(label='Open' if not self.expanded else 'Collapse', command=lambda: self.resize_widget(not self.expanded))
        menu.add_command(label='Pause' if self.running else 'Start', command=self.toggle)
        menu.add_command(label='Quit', command=self.root.destroy)
        menu.tk_popup(event.x_root, event.y_root)

    def resize_widget(self, expanded):
        self.expanded = expanded
        self.panel = 'timer'
        self.clear_entries()
        width, height = (340, 220) if expanded else (140, 48)
        screen = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        x = max(0, min(self.root.winfo_x(), screen[0] - width))
        y = max(0, min(self.root.winfo_y(), screen[1] - height))
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        if sys.platform == 'win32':
            self.canvas.configure(bg='#17232a' if expanded else '#010203')
            self.root.attributes('-transparentcolor', '' if expanded else '#010203')

    def click(self, event):
        if self.moved:
            return
        if not self.expanded:
            if event.x >= 119:
                self.root.destroy()
                return
            self.resize_widget(True)
            return
        x, y = event.x, event.y
        if self.panel == 'settings':
            if y < 38 and x > 285:
                self.clear_entries()
                self.panel = 'timer'
            elif y > 180:
                self.apply_settings()
            return
        if self.panel == 'history':
            if y < 38 and x > 285:
                self.panel = 'timer'
            return
        if y < 38:
            if x > 310: self.resize_widget(False)
            elif x > 275: self.open_settings()
            elif x > 240: self.panel = 'history'
        elif 104 <= x <= 236 and 39 <= y <= 171:
            self.resize_widget(False)
        elif y > 180:
            if x < 100: self.set_mode('focus')
            elif x < 165: self.toggle()
            elif x < 235: self.reset()
            else: self.set_mode('timer')

    def set_mode(self, mode):
        self.mode = mode
        self.running = False
        self.remaining = self.settings[mode] * 60
        self.total = self.remaining

    def toggle(self):
        if self.running:
            self.remaining = max(0, self.deadline - time.monotonic())
            self.running = False
        else:
            if self.remaining <= 0: self.reset()
            self.deadline = time.monotonic() + self.remaining
            self.running = True

    def reset(self):
        self.running = False
        self.remaining = self.settings[self.mode] * 60
        self.total = self.remaining

    def finish(self):
        self.running = False
        self.settings['history'].insert(0, {'time': datetime.now().strftime('%d %b %Y, %I:%M %p'), 'mode': self.mode, 'minutes': self.total / 60})
        self.settings['history'] = self.settings['history'][:100]
        self.save()
        self.root.bell()
        if self.mode in ('focus', 'break'):
            self.mode = 'break' if self.mode == 'focus' else 'focus'
            self.remaining = self.settings[self.mode] * 60
            self.total = self.remaining
            self.deadline = time.monotonic() + self.remaining
            self.running = True
        else:
            self.remaining = 0

    def tick(self):
        if self.running:
            self.remaining = max(0, self.deadline - time.monotonic())
            if self.remaining <= 0: self.finish()
        c = self.canvas
        c.delete('all')
        seconds = math.ceil(self.remaining)
        display = f'{seconds//60:02d}:{seconds%60:02d}' if seconds < 360000 else f'{seconds//3600}:{(seconds%3600)//60:02d}:{seconds%60:02d}'
        fraction = max(0, min(1, self.remaining / self.total)) if self.total else 0
        if not self.expanded:
            c.create_rectangle(24, 0, 116, 48, fill='#263f40', outline='')
            c.create_oval(0, 0, 48, 48, fill='#263f40', outline='')
            c.create_oval(92, 0, 140, 48, fill='#263f40', outline='')
            c.create_rectangle(24, 2, 116, 46, fill='#182d31', outline='')
            c.create_oval(2, 2, 46, 46, fill='#182d31', outline='')
            c.create_oval(94, 2, 138, 46, fill='#182d31', outline='')
            c.create_oval(8, 7, 42, 41, outline='#3b5e5b', width=3)
            if fraction > 0:
                c.create_arc(8, 7, 42, 41, start=90, extent=-359.9*fraction, style='arc', outline='#f2cc89', width=3)
            c.create_text(52, 14, text=self.mode.upper(), anchor='w', fill='#9bbeb0', font=('Courier New', 7, 'bold'))
            c.create_text(51, 31, text=display, anchor='w', fill='#fff3d9', font=('Courier New', 13, 'bold'))
            c.create_line(124, 20, 132, 28, fill='#b6c8be', width=2)
            c.create_line(132, 20, 124, 28, fill='#b6c8be', width=2)
            self.root.after(100, self.tick)
            return
        elapsed = time.monotonic() - self.scene_start
        scene = int(elapsed // 60) % len(self.frames)
        fade = min(10, int(max(0, elapsed % 60 - 58) * 5))
        c.create_image(0, 0, anchor='nw', image=self.frames[scene][fade])
        if self.panel != 'timer':
            self.draw_panel(c)
            self.root.after(100, self.tick)
            return
        c.create_rectangle(0, 0, 340, 36, fill='#12292d', stipple='gray75', outline='')
        c.create_rectangle(0, 180, 340, 220, fill='#12292d', stipple='gray75', outline='')
        c.create_rectangle(5, 5, 334, 214, outline='#c8aa79', width=1)
        c.create_rectangle(12, 14, 17, 19, fill='#f4cd87', outline='')
        c.create_text(23, 18, anchor='w', text='LITTLE POMODORO', fill='#fff1d6', font=('Courier New', 8, 'bold'))
        for left, right in ((238, 270), (274, 306), (310, 332)):
            c.create_rectangle(left, 9, right, 29, outline='#a3bbb0', fill='#263f40')
        c.create_text(254, 19, text='LOG', fill='#fff1d6', font=('Courier New', 8, 'bold'))
        c.create_text(290, 19, text='SET', fill='#fff1d6', font=('Courier New', 8, 'bold'))
        c.create_line(317, 19, 326, 19, fill='#fff1d6', width=2)
        c.create_oval(104, 39, 236, 171, outline='#829990', width=3)
        fraction = max(0, min(1, self.remaining / self.total)) if self.total else 0
        if fraction > 0:
            c.create_arc(104, 39, 236, 171, start=90, extent=-359.9*fraction, style='arc', outline='#f8d69a', width=4)
        seconds = math.ceil(self.remaining)
        display = f'{seconds//60:02d}:{seconds%60:02d}' if seconds < 360000 else f'{seconds//3600}:{(seconds%3600)//60:02d}:{seconds%60:02d}'
        c.create_text(171, 101, text=display, fill='#1b3031', font=('Courier New', 25, 'bold'))
        c.create_text(170, 99, text=display, fill='#fff6e5', font=('Courier New', 25, 'bold'))
        c.create_text(170, 133, text={'focus':'FOCUS', 'break':'BREAK', 'timer':'TIMER'}[self.mode], fill='#f8ddae', font=('Courier New', 9, 'bold'))
        c.create_rectangle(17, 188, 94, 210, fill='#52736a' if self.mode != 'timer' else '#283d3d', outline='#9eb3a1')
        c.create_rectangle(102, 188, 164, 210, fill='#d7b376', outline='#f8dca6')
        c.create_rectangle(170, 188, 230, 210, fill='#283d3d', outline='#9eb3a1')
        c.create_rectangle(237, 188, 322, 210, fill='#52736a' if self.mode == 'timer' else '#283d3d', outline='#9eb3a1')
        c.create_text(55, 199, text='FOCUS', fill='#fff4dd', font=('Courier New', 8, 'bold'))
        c.create_text(133, 199, text='PAUSE' if self.running else 'START', fill='#263a39', font=('Courier New', 8, 'bold'))
        c.create_text(200, 199, text='RESET', fill='#fff4dd', font=('Courier New', 8, 'bold'))
        c.create_text(280, 199, text='TIMER', fill='#fff4dd', font=('Courier New', 8, 'bold'))
        self.root.after(100, self.tick)

    def clear_entries(self):
        for entry in self.entries.values():
            entry.destroy()
        self.entries = {}

    def open_settings(self):
        self.panel = 'settings'
        self.error = ''
        for row, key in enumerate(('focus', 'break', 'timer')):
            entry = tk.Entry(self.root, width=5, bg='#334952', fg='white', insertbackground='white', relief='flat', font=('Segoe UI', 11), justify='center')
            entry.insert(0, str(self.settings[key]))
            entry.place(x=243, y=55 + row * 37, width=57, height=26)
            self.entries[key] = entry

    def apply_settings(self):
        try:
            values = {key: int(entry.get()) for key, entry in self.entries.items()}
            if any(v < 1 or v > 1440 for v in values.values()):
                raise ValueError()
        except ValueError:
            self.error = 'Use whole minutes from 1 to 1440'
            return
        self.settings.update(values)
        self.save()
        self.reset()
        self.clear_entries()
        self.panel = 'timer'

    def draw_panel(self, canvas):
        # A stippled dark overlay lets the artwork show through the settings panel.
        canvas.create_rectangle(0, 0, 340, 220, fill='#10232a', stipple='gray75', outline='')
        canvas.create_text(20, 20, anchor='w', text='SETTINGS' if self.panel == 'settings' else 'RECENT SESSIONS', fill='white', font=('Segoe UI', 10, 'bold'))
        canvas.create_line(312, 15, 322, 25, fill='white', width=2)
        canvas.create_line(322, 15, 312, 25, fill='white', width=2)
        if self.panel == 'settings':
            for row, label in enumerate(('Focus minutes', 'Break minutes', 'Timer minutes')):
                canvas.create_text(32, 68 + row * 37, anchor='w', text=label, fill='white', font=('Segoe UI', 10))
            canvas.create_text(170, 181, text=self.error, fill='#ffd4b7', font=('Segoe UI', 8))
            canvas.create_text(170, 202, text='SAVE SETTINGS', fill='white', font=('Segoe UI', 9, 'bold'))
        else:
            history = self.settings.get('history', [])[:5]
            if not history:
                canvas.create_text(20, 65, anchor='w', text='Completed sessions will appear here.', fill='white', font=('Segoe UI', 9))
            for row, item in enumerate(history):
                label = f"{item['time']}  -  {item['mode'].title()}  -  {item['minutes']:g} min"
                canvas.create_text(20, 55 + row * 28, anchor='w', text=label, fill='white', font=('Segoe UI', 9))

if __name__ == '__main__':
    App()
