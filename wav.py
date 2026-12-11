import numpy as np
from scipy import signal as si
from scipy.io.wavfile import write, read
import random
import os
    

PATH="sounds/"

def read_wav(file):

    fs,sound=read(file)
    num_sampl=sound.shape[0]
    sound_time=num_sampl/fs
        
    return sound,fs,sound_time

def write_wav(buff,fs,name):
    write(PATH+f"let_{name}.wav",int(fs),(buff*32767).astype(np.int16))






