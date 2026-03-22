import tkinter as tk

class GUI:
    def __init__(self, window):
        self.window = window
        self.btn_canvas = None
        self.btn_text = None
        self.create_btn()
        self.label = None
        self.create_label()

    def create_btn(self):
        self.btn_canvas = tk.Canvas(self.window, width=120, height=120, highlightthickness=0)
        self.btn_canvas.pack(pady=20)
        self.circle = self.btn_canvas.create_oval(10, 10, 110, 110, fill="lime", outline="black", tags="btn")
        self.btn_text = self.btn_canvas.create_text(60, 60, text="Начать", font=("", 14), tags="btn")
        
    def set_function_btn(self, function):
        self.btn_canvas.tag_bind('btn', "<Button-1>", lambda event: function())

    def create_label(self):
        self.label = tk.Label(self.window, text='Начните говорить', font=('', 30))
        self.label.place(x = 20, y = 20)
