import tkinter as tk
from tkinter import font as tkfont


class FiltersPanel(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="#1a1a1a")
        self.app = app
        
        title_font = tkfont.Font(family="Arial", size=14, weight="bold")
        title = tk.Label(
            self,
            text="Creative Filters",
            font=title_font,
            fg="#ffffff",
            bg="#1a1a1a"
        )
        title.pack(pady=10)
        
        # Button container
        btn_container = tk.Frame(self, bg="#1a1a1a")
        btn_container.pack(pady=10)
        
        btn_font = tkfont.Font(family="Arial", size=11)
        
        filters = [
            ("Invert", "invert"),
            ("Grayscale", "grayscale"),
            ("Threshold", "threshold")
        ]
        
        for name, filter_type in filters:
            btn = tk.Button(
                btn_container,
                text=name,
                font=btn_font,
                bg="#3b3b3b",
                fg="#ffffff",
                activebackground="#4b4b4b",
                activeforeground="#ffffff",
                bd=0,
                padx=18,
                pady=10,
                cursor="hand2",
                relief=tk.FLAT,
                command=lambda f=filter_type: app.apply_filter(f)
            )
            btn.pack(side=tk.LEFT, padx=10)
