from scipy import signal as si
from scipy import fft as f
import matplotlib.pyplot as plt
import numpy as np
import ros
from scipy.io.wavfile import write
import ctypes



#to do
# approximate bandwidths, and amps
    # how to determine higer formants
# noise/aspiration/ros ratio


_par = ctypes.CDLL('libpar.so')






class letter: 
    def __init__(self, F1, F2, width, time,type):
        self.type=type#important for rules:nastal,plsive,normal 
        #if plosive amps should be louder
        #if nastal anti-resonator should be used
        self.F1 = F1
        self.F2 = F2
        self.width = width
        self.time = time
        
        
letters = {
    'a': letter(620, 1315, 50, 1, 0), 
    'i': letter(270, 2250, 10, 3, 0),
    'e': letter(500, 1800, 50, 2, 0)       
           }














