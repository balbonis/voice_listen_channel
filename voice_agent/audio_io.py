import os,sys,subprocess
import sounddevice as sd
from scipy.io.wavfile import write

def record_audio(filename="recording.wav",samplerate=16000,duration_seconds=5):
    audio=sd.rec(int(duration_seconds*samplerate),samplerate=samplerate,channels=1,dtype="int16");sd.wait();write(filename,samplerate,audio);return filename

def play_audio_file(path):
    if sys.platform.startswith("win"): os.startfile(path)
    elif sys.platform=="darwin": subprocess.run(["open",path])
    else: subprocess.run(["xdg-open",path])
