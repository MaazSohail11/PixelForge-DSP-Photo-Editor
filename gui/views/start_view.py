import tkinter as tk

class StartView(tk.Frame):
    def __init__(self, master, on_open_click, bg_color="#1e1e1e", **kwargs):
        super().__init__(master, bg=bg_color, **kwargs)
        
        container = tk.Frame(self, bg=bg_color)
        container.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Big Plus Button
        plus_btn = tk.Button(container, text="+", font=("Arial", 40, "bold"), 
                             bg="#333333", fg="white", activebackground="#444444", activeforeground="white",
                             bd=0, relief=tk.FLAT, command=on_open_click)
        plus_btn.pack(ipadx=20, ipady=10)
        
        tk.Label(container, text="Open Photo", font=("Arial", 14), bg=bg_color, fg="#888888").pack(pady=10)
