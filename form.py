from scipy import signal as si
from scipy import fft as f
import matplotlib.pyplot as plt
import wav as w
import numpy as np
import librosa as li
from scipy.io.wavfile import write

Amp=1#amplitude of gloattl signal
Period0=1/100#  [s] okres pulsu
Open_time=0.3#part of pulse period when glottis is open
Transition_time=0.1#part of pulse period when glottis opens/closes

def Ros_src(t,T0,fs,A):
    
    tp=t%(T0*fs)
    To=T0*fs*Open_time#time of period when glottis is open
    Too=To*Transition_time
    Tc=To*(1-Transition_time)#time of period when glottis is closing 
    
    if(tp<=Too):
        out=0.5*A*(1-np.cos(np.pi*tp/Too))
    elif(tp<=To):
        out=A*np.cos(np.pi*(tp-Too)/(2*Tc))
    else:
        out=0

    return out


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







if np.max(np.abs(src)) > 0:
    sig=src/np.max(np.abs(src))

plot_sig_and_mel(sig,src,fs)
write("121hz_a_d100980.wav",int(fs),(sig*32767))




