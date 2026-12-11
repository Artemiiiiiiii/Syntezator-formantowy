from scipy import signal as si
from scipy import fft as f
import matplotlib.pyplot as plt
import numpy as np
import librosa as li
import ros
from scipy.io.wavfile import write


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

