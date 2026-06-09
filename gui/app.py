import tkinter as tk
from tkinter import filedialog, messagebox
from concurrent.futures import ThreadPoolExecutor

from gui.utils import load_image, save_image
from gui.views.start_view import StartView
from gui.views.editor_view import EditorView

from core.convolution import apply_convolution
from core.kernels import (
    get_box_blur_kernel, 
    get_sharpen_kernel, 
    get_edge_detection_kernel,
    get_gaussian_kernel
)
from core.point_ops import negative, to_grayscale, binary_threshold


class PhotoEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DSP Photo Editor")
        self.root.geometry("1200x800")
        self.root.configure(bg="#1a1a1a")
        
        self.executor = ThreadPoolExecutor(max_workers=1)
        
        # Data State
        self.original_image = None
        self.current_image = None
        self.history = []
        self.history_index = -1
        
        # UI State
        self.current_view = None
        self.show_start_screen()
        
    def show_start_screen(self):
        if self.current_view:
            self.current_view.destroy()
        self.current_view = StartView(self.root, self.load_image_action)
        self.current_view.pack(fill=tk.BOTH, expand=True)
        
    def show_editor_screen(self):
        if self.current_view:
            self.current_view.destroy()
        self.current_view = EditorView(self.root, self)
        self.current_view.pack(fill=tk.BOTH, expand=True)
        self.current_view.update_image(self.current_image)
        
        # Initialize history
        self.history = [self.current_image.copy()]
        self.history_index = 0

    # --- Actions ---
    def load_image_action(self):
        path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
        )
        if not path: 
            return
        try:
            self.original_image = load_image(path)
            self.current_image = self.original_image.copy()
            self.show_editor_screen()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def save_image_action(self):
        if self.current_image is None: 
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".png", 
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")]
        )
        if path:
            save_image(path, self.current_image)
            messagebox.showinfo("Success", "Image saved successfully!")
            
    def reset_image(self):
        """Reset to original image"""
        self.current_image = self.original_image.copy()
        self._save_history()
        self.current_view.update_image(self.current_image)
        
    def undo(self):
        """Undo last operation"""
        if self.history_index > 0:
            self.history_index -= 1
            self.current_image = self.history[self.history_index].copy()
            self.current_view.update_image(self.current_image)
            self.current_view.update_history_buttons()
            
    def redo(self):
        """Redo operation"""
        if self.history_index < len(self.history) - 1:
            self.history_index += 1
            self.current_image = self.history[self.history_index].copy()
            self.current_view.update_image(self.current_image)
            self.current_view.update_history_buttons()

    # --- DSP Logic ---
    def _debounce(self, func):
        """Debounce function calls to avoid excessive processing"""
        if hasattr(self, '_timer_id'):
            self.root.after_cancel(self._timer_id)
        self._timer_id = self.root.after(100, lambda: self._run_async(func))

    def _run_async(self, func):
        """Run function in background thread"""
        self.executor.submit(func)

    def _apply_kernel_and_update(self, kernel):
        """Apply convolution kernel and update UI (runs in background thread)"""
        res = apply_convolution(self.original_image, kernel)
        self.current_image = res
        # Schedule UI updates on main thread
        self.root.after(0, self._update_ui_after_processing)
    
    def _update_ui_after_processing(self):
        """Update UI after processing (runs on main thread)"""
        self._save_history()
        self.current_view.update_image(self.current_image)
        
    def _save_history(self):
        """Save current state to history"""
        # Remove future history if not at end
        self.history = self.history[:self.history_index + 1]
        self.history.append(self.current_image.copy())
        self.history_index += 1
        
        # Limit history to 20 items
        if len(self.history) > 20:
            self.history.pop(0)
            self.history_index -= 1
            
        if hasattr(self.current_view, 'update_history_buttons'):
            self.current_view.update_history_buttons()

    # --- Sharpness Sliders ---
    def on_sharpen_change(self, val):
        val = float(val)
        if val <= 0: 
            return self._reset_to_original()
        # Map slider value (0-10) to intensity (0-1)
        intensity = val / 10.0
        self._debounce(lambda: self._apply_kernel_and_update(
            get_sharpen_kernel(intensity)
        ))

    def on_blur_change(self, val):
        val = float(val)
        if val <= 0: 
            return self._reset_to_original()
        sigma = max(0.1, val / 2.0)
        ksize = int(sigma * 6) | 1
        self._debounce(lambda: self._apply_kernel_and_update(
            get_gaussian_kernel(ksize, sigma)
        ))

    def on_box_blur_change(self, val):
        val = float(val)
        if val <= 0: 
            return self._reset_to_original()
        size = int(val) * 2 + 1
        self._debounce(lambda: self._apply_kernel_and_update(
            get_box_blur_kernel(size)
        ))

    def on_edge_change(self, val):
        val = float(val)
        if val <= 0: 
            return self._reset_to_original()
        # Map slider value (0-10) to intensity (0-1)
        intensity = val / 10.0
        self._debounce(lambda: self._apply_kernel_and_update(
            get_edge_detection_kernel(intensity)
        ))

    def _reset_to_original(self):
        self.current_image = self.original_image.copy()
        self.current_view.update_image(self.current_image)

    # --- Filter Buttons ---
    def apply_filter(self, filter_name):
        """Apply filter and save to history"""
        if filter_name == "invert":
            self.current_image = negative(self.current_image)
        elif filter_name == "grayscale":
            self.current_image = to_grayscale(self.current_image)
        elif filter_name == "threshold":
            self.current_image = binary_threshold(self.current_image)
            
        self._save_history()
        self.current_view.update_image(self.current_image)
