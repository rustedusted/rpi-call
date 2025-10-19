import socket
import sounddevice as sd
import numpy as np
import struct
import queue
import threading

# Audio parameters
SAMPLE_RATE = 44100
CHANNELS = 1
SOURCE_BLOCKSIZE = 441
BLOCKSIZE = SOURCE_BLOCKSIZE
# BLOCKSIZE = 44100*5
PORT = 50006

# Setup socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))
print(f"Listening on port {PORT}...")


VoiceQueue = queue.Queue()
def get_audio(voiceQ):
    while sock:
        data, _ = sock.recvfrom(SOURCE_BLOCKSIZE * 4)
        samples = np.frombuffer(data, dtype=np.float32)
        voiceQ.put(samples.reshape(-1, CHANNELS))
t1 =  threading.Thread(target=get_audio,args=([VoiceQueue]))
t1.start()


# Callback for playback
def audio_callback(outdata, frames, time, status):
    if status:
        print(status)
    try:
        if VoiceQueue.qsize() != 0:
            samples = VoiceQueue.get()
            outdata[:len(samples)] = samples.reshape(-1,CHANNELS)
            print('working')
        else:
            x = 1/0
    except Exception:
        outdata.fill(0)

# Start output stream
with sd.OutputStream(channels=CHANNELS,
                     samplerate=SAMPLE_RATE,
                     blocksize=BLOCKSIZE,
                     dtype='float32',
                     callback=audio_callback):
    print("Streaming audio...")
    input("Press Enter to stop.\n")
