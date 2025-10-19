import sounddevice as sd

while True:
    first = sd.rec(10240,44100,3,'int16',blocking=True)
    sd.play(first, 44100)
    sd.wait()
