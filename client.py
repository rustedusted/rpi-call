import socket
import sounddevice as sd
import numpy as np

# Audio parameters
SAMPLE_RATE = 44100
CHANNELS = 1
BLOCKSIZE = 4410
SERVER_IP = ""  # change this to your server's IP
PORT = 50006

# Setup socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# sock.sendto("HEY".encode('utf-8'),(SERVER_IP, PORT))
# exit(0)

def callback(indata, frames, time, status):
    if status:
        print(status)
    # Send audio samples as bytes
    print(frames)
    sock.sendto(indata.tobytes(), (SERVER_IP, PORT))

with sd.InputStream(channels=CHANNELS,
                    samplerate=SAMPLE_RATE,
                    blocksize=BLOCKSIZE,
                    dtype='float32',
                    callback=callback):
    print("Streaming microphone...")
    input("Press Enter to stop.\n")
