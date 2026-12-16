from scipy import signal as si
from scipy import fft as ff
#import matplotlib.pyplot as plt
import wav as w
import numpy as np
# import librosa as li
from scipy.io.wavfile import write
import ros
import letters as l
import plot as plo
import sounddevice as sd

from letters import phoneme_lut


letter="pawie"
Amp = 1 #amplitude of gloattl signal
Period0 = 1 / 150 #[s] okres pulsu
Open_time = 0.05 #part of pulse period when glottis is open
Transition_time = 0.8 #part of pulse period when glottis opens/closes
fs = 48000

def butter(signal,fs,cutf,type):

    c1,c2=si.butter(N=4,Wn=cutf,fs=fs,btype=type)
    return si.filtfilt(c1,c2,signal)

def Klatt(f, w, src, fs):
    T = 1 / fs
    n = src.shape[0]
    y = np.zeros(n)
    gamma = -np.exp(-2 * np.pi * w * T)
    betta = 2 * np.exp(-np.pi * w * T) * np.cos(2 * np.pi * f * T)
    alfa = 1 - betta - gamma

    y[0] = alfa * src[0] 
    y[1] = alfa * src[1] + betta * y[0]
    for i in range(2, n):
        y[i] = alfa * src[i] + betta * y[i - 1] + gamma * y[i - 2]
    return y 

def antyKlatt(f, w, src, fs):
    T = 1 / fs
    n = src.shape[0]
    y = np.zeros(n)
    gamma = -np.exp(-2 * np.pi * w * T)
    betta = 2 * np.exp(-np.pi * w * T) * np.cos(2 * np.pi * f * T)
    alfa = 1 - betta - gamma
    a = 1  / alfa
    b = -betta / alfa
    c = -gamma / alfa
    n = src.shape[0]
    y = np.zeros(n)
    y[0] = a * src[0] 
    y[1] = a * src[1] + b * src[0]
    for i in range(2, n):
        y[i] = a * src[i] + b * src[i - 1] + c * src[i - 2]
    return y 

def db2lin(decybels):
    # MAX_DB_VALUE = 88
    MAX_DB_VALUE = 60
    if decybels is None or decybels == 0:
        return 0
    return 10**((decybels - MAX_DB_VALUE) / 20)

sim_tim=3

f0=100

# out=out0+out1+out2+out3

ross = ros.source_sig(Amp, Period0, Open_time, Transition_time)
ross.get_noise_range(fs)

#call befor using noise
ross.band_pass(1500,4000,fs)
ross.An=0



def test(letter):
    if letter == "":
        return np.zeros(5)
    global ross
    F4=3500
    F5=4000
    F6 = 4600
    Fnz = 450
    Fnp=270

    fs = 44100
    chunks = []
    sr_chunks = []
    Time = 0
    ross.get_noise_range(fs)
    #f0p.get_f0(sim_tim,[0.1],[0.1],[0.2],[0.2],f0)
    is_previous_digraph = False
    letter_ = letter.lower()
    for idx, i in enumerate(letter_):

        if is_previous_digraph:
            is_previous_digraph = False
            continue

        if i == " " or i == ".":
            out = np.zeros(int(0.3 * fs))
            chunks.append(out)
            continue

        if idx < len(letter_) - 1 and i + letter_[idx+1] in phoneme_lut:
            lit = phoneme_lut.get(i + letter_[idx+1])
            is_previous_digraph = True
        else:
            lit = phoneme_lut.get(i)

        if lit is None:
            continue
        # print(lit)
        #time in sec
        time_in_sec = 3 * lit.norm_dur*10**-3
        Time += time_in_sec
        #src= ros.source_sig(Amp, Period0, Open_time, Transition_time)
        if lit.type == "plosive":
            gain = 1.3
        else:
            gain = 1.0

        
        srcc = np.zeros(int(time_in_sec * fs))
        #ross.An=lit.noise_ratio
        ross.noise_ratio = lit.noise_ratio

        for j in range(int(time_in_sec * fs)):
            #srcc[j]=ross.Ros_src(j,fs)
            srcc[j]=ross.ratio_noise_sig(fs)

        srcc *= gain

        if lit.type == "nasal":
            srcc = Klatt(Fnp, 500, srcc, fs)
            srcc = antyKlatt(Fnz, 100, srcc, fs)
                    
        if lit.A2 is None:
            src = Klatt(lit.F1, lit.B1, srcc, fs)
            src += Klatt(lit.F2, lit.B2, src, fs)
            src += Klatt(lit.F3, lit.B3, src, fs)
            src += Klatt(F4, 300, src, fs)
            src += Klatt(F5, 250, src, fs)
            out = src
        else:
            out1 = Klatt(lit.F1, lit.B1, srcc, fs)
            out2 = Klatt(lit.F2, lit.B2, srcc * db2lin(lit.A2), fs)
            out3 = Klatt(lit.F3, lit.B3, srcc * db2lin(lit.A3), fs)
            out4 = Klatt(F4, 300, srcc * db2lin(lit.A4), fs)
            out5 = Klatt(F5, 250, srcc * db2lin(lit.A5), fs)
            out6 = Klatt(F6, 250, srcc * db2lin(lit.A6), fs)
            out7 = srcc * db2lin(lit.AB)
            out =  out1 + out2 + out3 + out4 + out5 + out6 + out7
        
        out = np.clip(out, 0, 1)
        srcc = np.clip(srcc, 0, 1)
        chunks.append(out)
        sr_chunks.append(srcc)

    finale_out = np.concatenate(chunks)
    sr_out = np.concatenate(sr_chunks)

    finale_out=butter(finale_out,fs,fs/2-400,"lowpass")
    
    # plo.plot_sig_and_mel(finale_out,sr_out,fs)
    # w.write_wav(finale_out,fs,letter)
    print(Time)
    return(finale_out)

        
        
a = "0"
while a != "":
    print("podaj fraze dla syntezatora")
    a = input()
    out = test(a)
    sd.play(out, 44100)



# out=butter(out,fs,fs/2-400,"lowpass")




