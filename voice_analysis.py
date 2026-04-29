import pyaudio,numpy as np,matplotlib.pyplot as plt
import speech_recognition as sr
import threading

RATE=16000
CHUNK=1024

def record(msg):
    p=pyaudio.PyAudio()
    stream=p.open(format=pyaudio.paInt16,channels=1,rate=RATE,input=True,frames_per_buffer=CHUNK)
    input(f'\n{msg}(Press ENTER to start)')
    print('Recording...(Press ENTER to stop)')
    frames=[]
    stop=False
    def stop_rec():
        nonlocal stop
        input()
        stop=True
    threading.Thread(target=stop_rec).start()
    while not stop:
        frames.append(stream.read(CHUNK,exception_on_overflow=False))
    stream.stop_stream()
    stream.close()
    p.terminate()
    return b''.join(frames)
def analyse(data):
    s=np.frombuffer(data,dtype=np.int16)
    return len(s)/RATE,np.mean(abs(s)),np.max(abs(s)),s
def transcribe(data):
    r=sr.Recognizer()
    try:
        return r.recognize_google(sr.AudioData(data,RATE,2))
    except:
        return 'Could not transcribe'
def show(label,stats,txt):
    d,avg,mx,_=stats
    print(f'\n---{label}---')
    print(f'Duration : {d:.2f}s | Avg : {avg:.0f} | Max : {mx:.0f}')
    print('Text :',txt)
def compare(a,b):
    print('\n––––Comparision––––')
    print('Longer :','1' if a[0]>b[0] else '2')
    print('Louder :','1' if a[1]>b[1] else '2')
def plot(a,b):
    t1=np.linspace(0,len(a[3])/RATE,len(a[3]))
    t2=np.linspace(0,len(b[3])/RATE,len(b[3]))
    plt.subplot(2,1,1)
    plt.plot(t1,a[3])
    plt.title('Recording 1')
    plt.subplot(2,1,1)
    plt.plot(t2,b[3])
    plt.title('Recording 2')
    plt.tight_layout()
    plt.show()
r1=record('Recording 1. Speak normally.')
s1=analyse(r1)
t1=transcribe(r1)
show('Recording 1',s1,t1)
r2=record('Recording 2. Speak differently.')
s2=analyse(r2)
t2=transcribe(r2)
show('Recording 2',s2,t2)
compare(s1,s2)
plot(s1,s2)