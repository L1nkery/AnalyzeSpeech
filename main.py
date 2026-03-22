import threading
import tkinter as tk
import time

from gui import GUI
from recognizer import Recognizer
from visualizer import draw_fft
from correctwriting import correct_writing

SAMPLERATE = 16000
CHANNELS = 1
CHUNK_DURATION = 0.1
BARS = 50
CANVAS_HEIGHT = 200

file = 'recorded'

window = tk.Tk()
window.title("Анализатор")
window.geometry('980x480')

gui = GUI(window)

fft_canvas = tk.Canvas(window, width=900, height=CANVAS_HEIGHT, bg="black")
fft_canvas.pack(pady=20)

rec = Recognizer(file)

recording_flag = False

def click():
    global recording_flag
    current = gui.btn_canvas.itemcget(gui.btn_text, "text")
    if current == "Начать":
        recording_flag = True
        gui.btn_canvas.itemconfigure(gui.btn_text, text="Закончить")
        gui.label.config(text="Идет запись...")
        threading.Thread(target=rec.start_recording).start()
        threading.Thread(target=update_fft_loop, daemon=True).start()
    else:
        recording_flag = False
        gui.btn_canvas.itemconfigure(gui.btn_text, text="Начать")
        gui.label.config(text="Остановка записи...")
        threading.Thread(target=stop_and_analyze, daemon=True).start()

gui.set_function_btn(click)

def stop_and_analyze():
    rec.stop_recording()
    gui.label.config(text="Запись завершена. Распознавание...")
    rec.analysis()
    correct_writing(file)
    gui.label.config(text=f"Текст готов!")

def update_fft_loop():
    while recording_flag:
        if rec.audio_buffer:
            last_chunk = rec.audio_buffer[-1].flatten()
            draw_fft(fft_canvas, last_chunk, BARS, CANVAS_HEIGHT)
        time.sleep(0.05)

window.mainloop()