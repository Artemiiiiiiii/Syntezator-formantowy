from scipy import signal as si
from scipy import fft as f
import matplotlib.pyplot as plt
import wav as w
import numpy as np
import librosa as li
import ros
from scipy.io.wavfile import write

Amp=1#amplitude of gloattl signal
Period0=1/100#  [s] okres pulsu
Open_time=0.3#part of pulse period when glottis is open
Transition_time=0.1#part of pulse period when glottis opens/closes



def plot_sig_and_mel(sig,src,fs):

    amp=li.feature.melspectrogram(y=sig, sr=fs, n_fft=1024, hop_length=256)
    amp_dB=li.power_to_db(amp,ref=np.max)

    ampp=li.feature.melspectrogram(y=src, sr=fs, n_fft=1024, hop_length=256)
    amp_dBb=li.power_to_db(ampp,ref=np.max)

    plt.figure(figsize=(8, 10), layout='constrained')
    plt.subplot(2,1,1)
    plt.title(f"fs:{fs}Hz") 
    li.display.specshow(amp_dB, sr=fs, hop_length=256, x_axis='time', y_axis='mel', cmap='inferno')
    
    plt.subplot(2,1,2)
    li.display.specshow(amp_dBb, sr=fs, hop_length=256, x_axis='time', y_axis='mel', cmap='inferno')
    #plt.plot(sig)


    plt.grid()
    plt.show()




sim_tim=3
fs=48000


f0=100
def do_src(sim_tim,fs):
    T0=f0**-1
    src=np.zeros(sim_tim*fs)
    for i in range(0,sim_tim*fs):
        src[i]=Ros_src(i,T0,fs,1)
    return src

src=do_src(sim_tim,fs)
out=np.zeros(src.shape[0])


letter="a"



    

def loop(let,time,fs):




    src=np.zeros(time*fs)
    sectoins_sec=[1,1,1]
    
    c=1

    for i in range(time*fs):
        

        if(i == int(np.sum(sectoins_sec[0:c])*int(fs)) and c < len(sectoins_sec) ):
            

            klatt(src[])

            c+=1 # breakpoints at next timestops







if np.max(np.abs(src)) > 0:
    sig=src/np.max(np.abs(src))

plot_sig_and_mel(sig,src,fs)
write("121hz_a_d100980.wav",int(fs),(sig*32767))




