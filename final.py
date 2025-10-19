import socket
import sounddevice as sd
import numpy as np
import struct
import queue
import threading

# Audio parameters
SAMPLE_RATE = 44100
CHANNELS = 1
BLOCKSIZE = 441
PORT = 50006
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
                x = 1/0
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

def MicrophoneHandler():
    def callback(indata, frames, time, status):
        if status:
            print(status)
        # Send audio samples as bytes
        print("microphone")
        if len(DESTINATION) == 2:
            print(DESTINATION)
            sock.sendto(indata.tobytes(), DESTINATION)

    with sd.InputStream(channels=CHANNELS,
                        samplerate=SAMPLE_RATE,
                        blocksize=BLOCKSIZE,
                        dtype='float32',
                        callback=callback):
        while True:
            pass

microphoneThread    = threading.Thread(name="Microphone", target=MicrophoneHandler)
speakerThread       = threading.Thread(name="Speaker", target=SpeakerHandler)

# microphoneThread.start()
speakerThread.start()

# microphoneThread.join()
speakerThread.join()
