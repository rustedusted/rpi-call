import socket
import sounddevice as sd
import numpy as np
import struct

# Audio parameters
SAMPLE_RATE = 44100
CHANNELS = 1
BLOCKSIZE = 1024
PORT = 50007

# Setup socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))
print(f"Listening on port {PORT}...")

# Callback for playback
def audio_callback(outdata, frames, time, status):
    if status:
        print(status)
    try:
        # Receive bytes from socket
        data, _ = sock.recvfrom(BLOCKSIZE * 4)
        samples = np.frombuffer(data, dtype=np.float32)
        outdata[:len(samples)] = samples.reshape(-1, CHANNELS)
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
