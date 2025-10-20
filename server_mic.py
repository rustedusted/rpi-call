import socket
import sounddevice as sd
import threading

# Audio parameters
SAMPLE_RATE = 10000
CHANNELS = 1
BLOCKSIZE = 100
PORT = 50007
DESTINATION = []

# Setup socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))
print(f"Listening on port {PORT}...")

def MicrophoneHandler():
    def SocketInput():
        while True:
            print('startred')
            data,addr = sock.recvfrom(1024)
            print(data.decode('utf-8'))
            print(addr)
            if len(DESTINATION) < 2 or addr[0] != DESTINATION[0] or addr[1] != DESTINATION[1]:
                DESTINATION.clear()
                DESTINATION.append(addr[0])
                DESTINATION.append(addr[1])
    SocketInputThread = threading.Thread(name="SocketInputThread", target=SocketInput)
    SocketInputThread.start()
    def callback(indata, frames, time, status):
        if status:
            print(status)
        # Send audio samples as bytes
        if len(DESTINATION) == 2:
            sock.sendto(indata.tobytes(), tuple(DESTINATION))

    with sd.InputStream(channels=CHANNELS,
                        samplerate=SAMPLE_RATE,
                        blocksize=BLOCKSIZE,
                        dtype='float32',
                        callback=callback):
        while True:
            pass


MicrophoneHandler()
# microphoneThread    = threading.Thread(name="Microphone", target=MicrophoneHandler)
# microphoneThread.start()
# microphoneThread.join()
