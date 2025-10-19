import socket
import sounddevice as sd
import numpy as np
import struct

# Audio parameters
SAMPLE_RATE = 44100
CHANNELS = 1
SOURCE_BLOCKSIZE = 4410
BLOCKSIZE = 44100
PORT = 50006

# Setup socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))
print(f"Listening on port {PORT}...")
# data = sock.recv(100)
# print(data.decode('utf-8'))
# exit(0)


# Callback for playback
def audio_callback(outdata, frames, time, status):
    if status:
        print(status)
    # try:
        # Receive bytes from socket
    samples = np.array([],dtype=np.float32)
    for _ in range(SOURCE_BLOCKSIZE,BLOCKSIZE+1,SOURCE_BLOCKSIZE):
        data, _ = sock.recvfrom(BLOCKSIZE * 5)
        temp = np.frombuffer(data, dtype=np.float32)
        samples = np.concatenate((samples,temp),dtype=np.float32)
    outdata[:len(samples)] = samples.reshape(-1, CHANNELS)
    print("working")
    # except Exception:
    #     outdata.fill(0)

# Start output stream
with sd.OutputStream(channels=CHANNELS,
                     samplerate=SAMPLE_RATE,
                     blocksize=BLOCKSIZE,
                     dtype='float32',
                     callback=audio_callback):
    print("Streaming audio...")
    input("Press Enter to stop.\n")
