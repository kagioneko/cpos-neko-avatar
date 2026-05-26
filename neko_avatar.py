import tkinter as tk
import random
import os
import json
import subprocess
import argparse

class CPOSNeko:
    def __init__(self, remote_host=None, remote_path=None):
        self.window = tk.Tk()
        self.remote_host = remote_host
        self.remote_path = remote_path
        
        # State: 0=Idle, 1=Walk, 2=Work, 3=Error
        self.state = 0
        self.pos_x = 200
        self.pos_y = 200
        
        # Windows/Linux Transparency Setup
        self.window.overrideredirect(True)
        self.window.attributes('-topmost', True)
        self.window.attributes('-transparentcolor', '#f0f0f0') # Specific to Windows
        self.window.config(bg='#f0f0f0')

        # Asset Loading
        self.assets = {}
        self.load_assets()

        # Display Label
        self.label = tk.Label(self.window, bg='#f0f0f0')
        self.label.pack()

        # Drag Support
        self.label.bind("<ButtonPress-1>", self.start_move)
        self.label.bind("<B1-Motion>", self.do_move)

        self.update_loop()
        self.window.mainloop()

    def load_assets(self):
        # Try to load custom images from assets/ folder
        for s in ['idle', 'sleep', 'walk', 'work', 'error']:
            path = f"assets/neko_{s}.png"
            if os.path.exists(path):
                try:
                    self.assets[s] = tk.PhotoImage(file=path)
                except:
                    self.assets[s] = None
            else:
                self.assets[s] = None

    def start_move(self, event):
        self.x, self.y = event.x, event.y

    def do_move(self, event):
        x = self.window.winfo_x() + (event.x - self.x)
        y = self.window.winfo_y() + (event.y - self.y)
        self.window.geometry(f"+{x}+{y}")
        self.pos_x, self.pos_y = x, y

    def sync_data(self):
        if self.remote_host and self.remote_path:
            try:
                # Silently sync via SCP
                subprocess.run(["scp", f"{self.remote_host}:{self.remote_path}", "data/intelligence.json"], 
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except:
                pass

    def check_state(self):
        self.sync_data()
        path = "data/intelligence.json"
        try:
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    last_journal = len(data[-1].get('journal', []))
                    if last_journal > 5: self.state = 2 # Work
                    elif last_journal == 0: self.state = 0 # Idle
                    else: self.state = 1 # Walk/Active
            else:
                self.state = random.choice([0, 1])
        except:
            self.state = 3

    def update_loop(self):
        self.check_state()
        
        # Behavior / Appearance Logic
        face, color, img_key = "", "", ""
        if self.state == 0:
            face, color, img_key = "(=^･ω･^=)", "#00ffcc", "idle"
            if random.random() > 0.8: face, color, img_key = "( = - ω - = )zzZ", "#8b949e", "sleep"
        elif self.state == 1:
            face, color, img_key = "((( =^ > ω <^)", "#ffcc00", "walk"
            self.pos_x += random.randint(-15, 15)
            self.pos_y += random.randint(-10, 10)
        elif self.state == 2:
            face, color, img_key = "!!(=☆ω☆=)!!", "#ff3300", "work"
        else:
            face, color, img_key = "Σ(=; ﾟ Д ﾟ =)", "#ff00ff", "error"

        # Apply Appearance
        if self.assets.get(img_key):
            self.label.config(image=self.assets[img_key], text="")
        else:
            self.label.config(text=face, fg=color, font=("Consolas", 24, "bold"), image="")

        # Boundary Check
        sw, sh = self.window.winfo_screenwidth(), self.window.winfo_screenheight()
        self.pos_x = max(0, min(sw - 200, self.pos_x))
        self.pos_y = max(0, min(sh - 100, self.pos_y))
        
        self.window.geometry(f"+{self.pos_x}+{self.pos_y}")
        self.window.after(1000, self.update_loop)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", help="Remote SSH host (e.g. user@vps-ip)")
    parser.add_argument("--path", help="Path to intelligence.json on remote host")
    args = parser.parse_args()
    CPOSNeko(remote_host=args.host, remote_path=args.path)
