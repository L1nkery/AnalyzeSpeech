import numpy as np

def draw_fft(canvas, samples, bars, canvas_height):
    fft = np.fft.rfft(samples)
    magnitude = np.abs(fft)
    magnitude = magnitude[:bars]

    if np.max(magnitude) != 0:
        magnitude = magnitude / np.max(magnitude)

    canvas.delete("all")
    bar_width = canvas.winfo_width() / bars

    for i, mag in enumerate(magnitude):
        h = mag * canvas_height
        x0 = i * bar_width
        y0 = canvas_height - h
        x1 = x0 + bar_width - 2
        y1 = canvas_height
        r = int(255 * mag)
        g = int(255 * (1 - mag))
        color = f'#{r:02x}{g:02x}00'
        canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="")