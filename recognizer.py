import sounddevice as sd
from scipy.io.wavfile import write
import whisper
from pathlib import Path
import numpy as np
from datetime import date

class Recognizer:
    def __init__(self, file = 'recorded'):
        self.samplerate = 16000
        self.channels = 1
        self.audio_path = Path(file+ '.wav').resolve()
        self.text_file = file + '.txt'
        self.model = whisper.load_model("small")
        self.audio_buffer = []
        self.recording = False
        self.stream = None

    def start_recording(self, chunk_duration=0.1):
        self.audio_buffer = []
        self.recording = True

        def callback(indata, frames, time, status):
            if status:
                print(status)
            self.audio_buffer.append(indata.copy())

        self.stream = sd.InputStream(
            samplerate=self.samplerate,
            channels=self.channels,
            callback=callback,
            blocksize=int(self.samplerate * chunk_duration)
        )
        self.stream.start()

    def stop_recording(self):
        if not self.stream:
            return np.array([])

        self.recording = False
        self.stream.stop()
        self.stream.close()
        self.stream = None

        if not self.audio_buffer:
            return np.array([])

        full_audio = np.concatenate(self.audio_buffer, axis=0)
        self.save_wav(full_audio)
        return full_audio

    def save_wav(self, audio_array):
        write(self.audio_path, self.samplerate, (audio_array * 32767).astype(np.int16))

    def analysis(self):
        result = self.model.transcribe(str(self.audio_path), language="ru")

        with open(self.text_file, "w", encoding="utf-8") as f:
            today = date.today()
            f.write(f"{today}\n")
            for segment in result["segments"]:
                start = segment["start"]
                end = segment["end"]
                text = segment["text"].strip()
                f.write(f"[{start:.2f} - {end:.2f}] {text}\n")