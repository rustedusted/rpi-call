import socket
import sounddevice as sd
import threading
import sys

# Audio parameters
SAMPLE_RATE = 10000
CHANNELS = 1
BLOCKSIZE = 1000
DESTINATION = (sys.argv[1], int(sys.argv[2]))

# Setup socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
def MicrophoneHandler():
    def callback(indata, frames, time, status):
        if status:
            print(status)
        if len(DESTINATION) == 2:
            sock.sendto(indata.tobytes(), DESTINATION)

    with sd.InputStream(channels=CHANNELS,
                        samplerate=SAMPLE_RATE,
                        blocksize=BLOCKSIZE,
                        dtype='float32',
                        callback=callback):
        print("inside")
        while True:
            pass


print("started")
MicrophoneHandler()
