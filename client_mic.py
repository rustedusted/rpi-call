import os
import sys
import socket
import sounddevice as sd


# Setup socket
DESTINATION = (sys.argv[1], int(sys.argv[2])) if len(sys.argv) >= 3 else (os.getenv("thinkpad"), 50006)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def MicrophoneHandler(sock, destination=(os.getenv("SBC"), 50006), sample_rate=10000, channels=1, blocksize=100):
    def callback(indata, frames, time, status):
        if status:
            print(status)
        if len(destination) == 2:
            sock.sendto(indata.tobytes(), destination)

    with sd.InputStream(channels=channels,
                        samplerate=sample_rate,
                        blocksize=blocksize,
                        dtype='float32',
                        callback=callback):
        while True:
            pass


MicrophoneHandler(sock=sock,destination=DESTINATION)
