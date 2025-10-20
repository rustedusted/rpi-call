import socket
import sounddevice as sd
import numpy as np
import struct
import queue
import threading

# Audio parameters
SAMPLE_RATE = 10000
CHANNELS = 1
BLOCKSIZE = 100
PORT = 50007
DESTINATION = ()

# Setup socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))
print(f"Listening on port {PORT}...")

# Speaker is used by this function
def SpeakerHandler():
    VoiceQueue = queue.Queue()
    def socketInput(voiceQ):
        while sock:
            data, DESTINATION = sock.recvfrom(BLOCKSIZE * 4)
            print("got data")
            samples = np.frombuffer(data, dtype=np.float32)
            voiceQ.put(samples.reshape(-1, CHANNELS))
    socketInputThread =  threading.Thread(target=socketInput,args=([VoiceQueue]),name="SocketInput")
    socketInputThread.start() # get input from socket

    def callback(outdata, frames, time, status):
        if status:
            print(status)
        try:
            if VoiceQueue.qsize() != 0:
                samples = VoiceQueue.get()
                outdata[:len(samples)] = samples.reshape(-1,CHANNELS)
            else:
                outdata.fill(0)
        except Exception:
            outdata.fill(0)

    # Start output stream
    with sd.OutputStream(channels=CHANNELS,
                        samplerate=SAMPLE_RATE,
                        blocksize=BLOCKSIZE,
                        dtype='float32',
                        callback=callback):
        while True:
            pass



# speakerThread       = threading.Thread(name="Speaker", target=SpeakerHandler)
# speakerThread.start()
# speakerThread.join()

# MicrophoneHandler()
SpeakerHandler()
