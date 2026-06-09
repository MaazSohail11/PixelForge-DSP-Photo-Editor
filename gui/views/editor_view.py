import tkinter as tk
from tkinter import font as tkfont
from gui.components.navigation_bar import NavigationBar
from gui.components.tool_panel import ToolPanel
from gui.utils import array_to_photoimage


class EditorView(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg="#1a1a1a")  # ← Fixed: explicit bg color
        self.app = app
        self.photo_image = None
        
        # Top navigation bar
        self.nav_bar = NavigationBar(self, app)
        self.nav_bar.pack(fill=tk.X, side=tk.TOP)
        
        # Canvas for image display
        canvas_frame = tk.Frame(self, bg="#0f0f0f")
        canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        self.canvas = tk.Canvas(
            canvas_frame,
            bg="#0f0f0f",
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Bottom tool panel (expandable)
        self.tool_panel = ToolPanel(self, app)
        self.tool_panel.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Bind resize
        self.canvas.bind("<Configure>", lambda e: self._on_resize())
        
    def _on_resize(self):
        """Handle canvas resize"""
        if self.app.current_image is not None:
            self.update_image(self.app.current_image)
        
    def update_image(self, image_array):
        """Update canvas with new image"""
        if image_array is None:
            return
            
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width <= 1 or canvas_height <= 1:
            self.after(100, lambda: self.update_image(image_array))
            return
        
        # Convert and resize image
        self.photo_image = array_to_photoimage(
            image_array, 
            max_size=(canvas_width - 40, canvas_height - 40)
        )
        
        # Display on canvas
        self.canvas.delete("all")
        self.canvas.create_image(
            canvas_width // 2,
            canvas_height // 2,
            image=self.photo_image,
            anchor="center"
        )
        
        # Update status
        if hasattr(self.nav_bar, 'update_status'):
            h, w = image_array.shape[:2]
            self.nav_bar.update_status(f"{w}×{h}px")
            
    def update_history_buttons(self):
        """Update undo/redo button states"""
        if hasattr(self.nav_bar, 'update_history_buttons'):
            self.nav_bar.update_history_buttons(
                self.app.history_index,
                len(self.app.history)
            )
