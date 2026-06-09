import tkinter as tk
from tkinter import font as tkfont


class SharpnessPanel(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="#1a1a1a")
        self.app = app
        
        title_font = tkfont.Font(family="Arial", size=14, weight="bold")
        title = tk.Label(
            self,
            text="Sharpness Controls",
            font=title_font,
            fg="#ffffff",
            bg="#1a1a1a"
        )
        title.pack(pady=10)
        
        # Sliders container
        slider_container = tk.Frame(self, bg="#1a1a1a")
        slider_container.pack(fill=tk.X, padx=20)
        
        # Create sliders
        self.create_slider(slider_container, "Sharpen", app.on_sharpen_change, 0, 10)
        self.create_slider(slider_container, "Blur", app.on_blur_change, 0, 10)
        self.create_slider(slider_container, "Box Blur", app.on_box_blur_change, 0, 10)
        self.create_slider(slider_container, "Edge Detect", app.on_edge_change, 0, 10)
        
    def create_slider(self, parent, label_text, command, from_, to):
        frame = tk.Frame(parent, bg="#1a1a1a")
        frame.pack(side=tk.LEFT, padx=12, fill=tk.X, expand=True)
        
        label_font = tkfont.Font(family="Arial", size=11)
        label = tk.Label(
            frame,
            text=label_text,
            font=label_font,
            fg="#cccccc",
            bg="#1a1a1a"
        )
        label.pack()
        
        slider = tk.Scale(
            frame,
            from_=from_,
            to=to,
            orient=tk.HORIZONTAL,
            bg="#2b2b2b",
            fg="#ffffff",
            activebackground="#3b3b3b",
            troughcolor="#1a1a1a",
            highlightthickness=0,
            bd=0,
            length=180,
            command=command,
            resolution=0.1
        )
        slider.set(0)
        slider.pack(fill=tk.X, pady=5)
