import tkinter as tk
from tkinter import font as tkfont
from gui.components.panels import SharpnessPanel, FiltersPanel


class ToolPanel(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="#2b2b2b", height=80)
        self.app = app
        self.pack_propagate(False)
        
        self.current_panel = None
        self.active_button = None
        
        self.setup_main_buttons()
        
    def setup_main_buttons(self):
        # Main button container
        btn_container = tk.Frame(self, bg="#2b2b2b")
        btn_container.pack(pady=18)
        
        btn_font = tkfont.Font(family="Arial", size=13, weight="bold")
        
        # Sharpness button
        self.sharpness_btn = tk.Button(
            btn_container,
            text="✨ Sharpness",
            font=btn_font,
            bg="#3b3b3b",
            fg="#ffffff",
            activebackground="#4b4b4b",
            activeforeground="#ffffff",
            bd=0,
            padx=20,
            pady=12,
            cursor="hand2",
            relief=tk.FLAT,
            command=self.toggle_sharpness_panel
        )
        self.sharpness_btn.pack(side=tk.LEFT, padx=12)
        
        # Filters button
        self.filters_btn = tk.Button(
            btn_container,
            text="🎨 Filters",
            font=btn_font,
            bg="#3b3b3b",
            fg="#ffffff",
            activebackground="#4b4b4b",
            activeforeground="#ffffff",
            bd=0,
            padx=20,
            pady=12,
            cursor="hand2",
            relief=tk.FLAT,
            command=self.toggle_filters_panel
        )
        self.filters_btn.pack(side=tk.LEFT, padx=12)
        
    def toggle_sharpness_panel(self):
        if self.current_panel and self.active_button == "sharpness":
            self.close_panel()
        else:
            self.open_panel("sharpness", SharpnessPanel)
            
    def toggle_filters_panel(self):
        if self.current_panel and self.active_button == "filters":
            self.close_panel()
        else:
            self.open_panel("filters", FiltersPanel)
            
    def open_panel(self, button_name, panel_class):
        # Highlight active button
        self.reset_button_colors()
        
        if button_name == "sharpness":
            self.sharpness_btn.config(bg="#0d7377")
        elif button_name == "filters":
            self.filters_btn.config(bg="#0d7377")
            
        self.active_button = button_name
        
        # Show panel
        if self.current_panel:
            self.current_panel.destroy()
            
        self.configure(height=220)
        self.current_panel = panel_class(self, self.app)
        self.current_panel.pack(fill=tk.X, padx=25, pady=(0, 15))
        
    def close_panel(self):
        if self.current_panel:
            self.current_panel.destroy()
            self.current_panel = None
        self.configure(height=80)
        self.reset_button_colors()
        self.active_button = None
        
    def reset_button_colors(self):
        self.sharpness_btn.config(bg="#3b3b3b")
        self.filters_btn.config(bg="#3b3b3b")
