import os
import sys
import socket
import threading
import sounddevice as sd
import numpy as np
import queue

#Socket setup
DESTINATION = (sys.argv[1], int(sys.argv[2])) if len(sys.argv) >= 3 else (os.getenv("SBC"), 50007)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto("ping".encode('utf-8'),DESTINATION)
print(f"ping sent to {DESTINATION}")

def SpeakerHandler(sock, sample_rate=10000, channels=1, blocksize=100):

    VoiceQueue = queue.Queue()
    def socketInput(voiceQ):
        while sock:
            data, _ = sock.recvfrom(blocksize * 4)
            samples = np.frombuffer(data, dtype=np.float32)
            voiceQ.put(samples.reshape(-1, channels))
    socketInputThread =  threading.Thread(target=socketInput,args=([VoiceQueue]),name="SocketInput")
    socketInputThread.start() # get input from socket

    def callback(outdata, frames, time, status):
        if status:
            print(status)
        try:
            if VoiceQueue.qsize() != 0:
                samples = VoiceQueue.get()
                outdata[:len(samples)] = samples.reshape(-1,channels)
            else:
                outdata.fill(0)
        except Exception:
            outdata.fill(0)

    # Start output stream
    with sd.OutputStream(channels=channels,
                        samplerate=sample_rate,
                        blocksize=blocksize,
                        dtype='float32',
                        callback=callback):
        while True:
            pass


SpeakerHandler(sock=sock)
