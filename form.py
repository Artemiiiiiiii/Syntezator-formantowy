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

from letters import phoneme_lut


Amp = 0.5 #amplitude of gloattl signal
Period0 = 1 / 100 #[s] okres pulsu
Open_time = 0.3 #part of pulse period when glottis is open
Transition_time = 0.01 #part of pulse period when glottis opens/closes
fs = 48000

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
    b = -betta / a
    c = -gamma / a
    n = src.shape[0]
    y = np.zeros(n)
    y[0] = a * src[0] 
    y[1] = a * src[1] + b * src[0]
    for i in range(2, n):
        y[i] = a * src[i] + b * src[i - 1] + c * src[i - 2]
    return y 

sim_tim=3

f0=100

def do_src(sim_tim,fs):
    global Amp, Period0, Open_time, Transition_time
    ros_class = ros.source_sig(Amp, Period0, Open_time, Transition_time)
    T0=f0**-1
    src=np.zeros(sim_tim*fs)
    for i in range(0,sim_tim*fs):
        src[i] = ros_class.Ros_src(T0,fs)
    return src



src = do_src(sim_tim, fs)
out = np.zeros(src.shape[0])


letter="e"


def loop(let,time,fs):

    text = "aiu"
    
    src = np.zeros(time*fs)
    sectoins_sec = [1,1,1]
    
    c = 1

    # for i in range(time*fs):
            
        # klatt(src[])


if np.max(np.abs(src)) > 0:
    sig=src/np.max(np.abs(src))

# out0 = Klatt(l.letters[letter].F1, l.letters[letter].width, src, fs)
# out1 = Klatt(l.letters[letter].F2, l.letters[letter].width, src, fs)
out2 = Klatt(2500,110, src, fs)
out3 = Klatt(3500,6000, src, fs)

# out=out0+out1+out2+out3

rat=1/(2*fs)

ross = ros.source_sig(Amp, Period0, Open_time, Transition_time)
ross.get_noise_range(fs)
ouut=np.zeros(2*fs)
ouutt=np.zeros(2*fs)
ouuttt=np.zeros(2*fs)

#call befor using noise
ross.band_pass(3000,2000,fs)
ross.An=0
for i in range(2*fs):
    ouutt[i]=ross.noise_filtered()

    ouuttt[i]=ross.Ros_src(i,fs)

    ouut[i]=ross.ratio_noise_sig(i,fs)
    ross.An+=1/(2*fs)




def test():
    global ross
    F4=3500
    F5=4000
    Fnz = 240
    
    fs = 44100
    chunks = []
    Time = 0 
    
    #f0p.get_f0(sim_tim,[0.1],[0.1],[0.2],[0.2],f0)

    for i in "work":
        
        lit = phoneme_lut.get(i)

        


        # print(lit)
        #time in sec
<<<<<<< HEAD
     #  time_in_sec = 3 * lit.norm_dur*10**-3
     #  Time += time_in_sec
     #  #set noise/source ratio for source
     #  #src= ros.source_sig(Amp, Period0, Open_time, Transition_time)
     #  if lit.type == "plsive":
     #      ross.Amp = 0.7
     #  else:
     #      ross.Amp = 0.5
     #  
     #  rat = lit.noise_ratio  
     #  src = np.zeros(int(time_in_sec * fs))
     #  for j in range(int(time_in_sec * fs)):
     #      src[j]=ross.ratio_noise_sig(rat,i,fs)

     #  if lit.type == "nastal":
     #      src = antyKlatt(Fnz, 50, src, fs)
     #  out0 = Klatt(lit.F1, lit.width, src, fs)
     #  out1 = Klatt(lit.F2, lit.width, src, fs)
     #  out2 = Klatt(lit.F3, lit.width, src, fs)
     #  out3 = Klatt(F4, lit.width, src, fs)
     #  out4 = Klatt(F5, lit.width, src, fs)
     #  out5 = Klatt(F5, lit.width, src, fs)

     #  out = out0 + out1 + out2 + out3 + out4 +out5
=======
        time_in_sec = 3 * lit.norm_dur*10**-3
        Time += time_in_sec
        #src= ros.source_sig(Amp, Period0, Open_time, Transition_time)
        if lit.type == "plsive":
            ross.Amp = 0.7
        else:
            ross.Amp = 0.5
        
        rat = lit.noise_ratio  
        src = np.zeros(int(time_in_sec * fs))
        for j in range(int(time_in_sec * fs)):
            src[j]=ross.ratio_noise_sig(rat,i,fs)

        if lit.type == "nastal":
            src = antyKlatt(Fnz, 50, src, fs)
        out0 = Klatt(lit.F1, lit.B1, src, fs)
        out1 = Klatt(lit.F2, lit.B2, src, fs)
        out2 = Klatt(lit.F3, lit.B3, src, fs)
        out3 = Klatt(F4, lit.B1, src, fs)
        out4 = Klatt(F5, lit.B2, src, fs)
        out5 = Klatt(F5, lit.B3, src, fs)

        out = out0 + out1 + out2 + out3 + out4 +out5
        np.clip(out, 0, 1)
>>>>>>> a84d965 (letter from Klat)
        chunks.append(out)
    finale_out = np.concatenate(chunks)
    w.write_wav(finale_out, fs, "wszystko")
    print(Time)

        
        

#test()

# print("min",ross.noise_range)
# print("max",np.max(src))
# print("min",np.min(src))

plo.plot_sig_and_mel(ouutt,ouuttt,fs)
#plot_sig_and_mel(sig,src,fs)
w.write_wav(out,fs,letter)



