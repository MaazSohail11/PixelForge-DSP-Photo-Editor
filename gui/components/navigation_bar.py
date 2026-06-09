import tkinter as tk
from tkinter import font as tkfont


class NavigationBar(tk.Frame):
    def __init__(self, master, app, bg_color="#252525", **kwargs):
        super().__init__(master, bg=bg_color, height=60, **kwargs)
        self.app = app
        self.bg_color = bg_color
        self.pack_propagate(False)
        
        # Left side - action buttons
        left_frame = tk.Frame(self, bg=bg_color)
        left_frame.pack(side=tk.LEFT, padx=15, pady=10)
        
        btn_font = tkfont.Font(family="Arial", size=10, weight="bold")
        
        # Save button
        self.save_btn = tk.Button(
            left_frame,
            text="💾 Save",
            font=btn_font,
            bg="#0d7377",
            fg="white",
            activebackground="#0a5c5f",
            activeforeground="white",
            bd=0,
            padx=15,
            pady=8,
            cursor="hand2",
            relief=tk.FLAT,
            command=app.save_image_action
        )
        self.save_btn.pack(side=tk.LEFT, padx=5)
        
        # Reset button
        self.reset_btn = tk.Button(
            left_frame,
            text="🔄 Reset",
            font=btn_font,
            bg="#d97706",
            fg="white",
            activebackground="#b45309",
            activeforeground="white",
            bd=0,
            padx=15,
            pady=8,
            cursor="hand2",
            relief=tk.FLAT,
            command=app.reset_image
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # Center - History buttons
        center_frame = tk.Frame(self, bg=bg_color)
        center_frame.pack(side=tk.LEFT, padx=15, pady=10)
        
        # Undo button
        self.undo_btn = tk.Button(
            center_frame,
            text="↶ Undo",
            font=btn_font,
            bg="#3b3b3b",
            fg="white",
            activebackground="#4b4b4b",
            activeforeground="white",
            bd=0,
            padx=15,
            pady=8,
            cursor="hand2",
            relief=tk.FLAT,
            command=app.undo,
            state=tk.DISABLED
        )
        self.undo_btn.pack(side=tk.LEFT, padx=5)
        
        # Redo button
        self.redo_btn = tk.Button(
            center_frame,
            text="↷ Redo",
            font=btn_font,
            bg="#3b3b3b",
            fg="white",
            activebackground="#4b4b4b",
            activeforeground="white",
            bd=0,
            padx=15,
            pady=8,
            cursor="hand2",
            relief=tk.FLAT,
            command=app.redo,
            state=tk.DISABLED
        )
        self.redo_btn.pack(side=tk.LEFT, padx=5)
        
        # Right side - status label
        self.status_label = tk.Label(
            self,
            text="Ready",
            font=("Arial", 10),
            fg="#888888",
            bg=bg_color
        )
        self.status_label.pack(side=tk.RIGHT, padx=15)
        
    def update_history_buttons(self, history_index, history_length):
        """Enable/disable undo/redo buttons based on history state"""
        if history_index > 0:
            self.undo_btn.config(state=tk.NORMAL, bg="#3b3b3b")
        else:
            self.undo_btn.config(state=tk.DISABLED, bg="#2b2b2b")
            
        if history_index < history_length - 1:
            self.redo_btn.config(state=tk.NORMAL, bg="#3b3b3b")
        else:
            self.redo_btn.config(state=tk.DISABLED, bg="#2b2b2b")
            
    def update_status(self, text):
        """Update status label"""
        self.status_label.config(text=text)
