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








class letter: 
    def __init__(self, F1, F2, F3 , width, time,type,mdur,ndur,noi_r):
        self.type=type#important for rules:nastal,plsive,normal 
        #if plosive amps should be louder
        #if nastal anti-resonator should be used
        self.F1 = F1
        self.F2 = F2
        self.F3 = F3
        self.width = width
        self.time = time



        self.noise_ratio=noi_r
        self.min_dur=mdur
        self.norm_dur=ndur














phoneme_lut: dict[str, letter] = {
    # =========================================================================
    # SAMOGŁOSKI (POLSKIE I OGÓLNE IPA)
    # =========================================================================
    # IPA    F1    F2    F3    width  time   type      mdur  ndur  noi_r
    "a":   letter(F1=730, F2=1250, F3=2450, width=70,  time=127.0, type="normal", mdur=79.0, ndur=127.0, noi_r=0.02),
    "ɛ":   letter(F1=560, F2=1800, F3=2500, width=70,  time=111.0, type="normal", mdur=63.0, ndur=111.0, noi_r=0.02),
    "e":   letter(F1=450, F2=2000, F3=2600, width=70,  time=111.0, type="normal", mdur=63.0, ndur=111.0, noi_r=0.02),
    "i":   letter(F1=275, F2=2270, F3=3000, width=65,  time=93.0,  type="normal", mdur=55.0, ndur=93.0,  noi_r=0.02),
    "ɨ":   letter(F1=360, F2=1750, F3=2550, width=70,  time=88.0,  type="normal", mdur=45.0, ndur=88.0,  noi_r=0.02),
    "ɔ":   letter(F1=565, F2=900,  F3=2420, width=75,  time=103.0, type="normal", mdur=68.0, ndur=103.0, noi_r=0.02),
    "o":   letter(F1=440, F2=840,  F3=2410, width=75,  time=103.0, type="normal", mdur=68.0, ndur=103.0, noi_r=0.02),
    "u":   letter(F1=305, F2=780,  F3=2300, width=70,  time=99.0,  type="normal", mdur=57.0, ndur=99.0,  noi_r=0.02),
    "ə":   letter(F1=500, F2=1500, F3=2500, width=75,  time=140.0, type="normal", mdur=50.0, ndur=140.0, noi_r=0.03),

    # =========================================================================
    # SPÓŁGŁOSKI NOSOWE ("nastal" -> antyrezonator nosowy)
    # =========================================================================
    # IPA    F1    F2    F3    width  time   type      mdur  ndur  noi_r
    "m":   letter(F1=250, F2=1000, F3=2200, width=90,  time=86.0,  type="nastal", mdur=52.0, ndur=86.0,  noi_r=0.05),
    "n":   letter(F1=250, F2=1500, F3=2400, width=90,  time=91.0,  type="nastal", mdur=50.0, ndur=91.0,  noi_r=0.05),
    "ɲ":   letter(F1=250, F2=2500, F3=2600, width=85,  time=76.0,  type="nastal", mdur=43.0, ndur=76.0,  noi_r=0.05),
    "ŋ":   letter(F1=260, F2=2300, F3=2300, width=90,  time=72.0,  type="nastal", mdur=47.0, ndur=72.0,  noi_r=0.05),

    # =========================================================================
    # SPÓŁGŁOSKI ZWARTE I ZWARTO-SZCZELINOWE ("plsive" -> wyższa ampl. wybuchu)
    # =========================================================================
    # IPA    F1    F2    F3    width  time   type      mdur  ndur  noi_r
    "p":   letter(F1=260, F2=1000, F3=2200, width=110, time=93.0,  type="plsive", mdur=52.0, ndur=93.0,  noi_r=0.75),
    "b":   letter(F1=250, F2=1000, F3=2200, width=100, time=88.0,  type="plsive", mdur=61.0, ndur=88.0,  noi_r=0.45),
    "t":   letter(F1=300, F2=1600, F3=2500, width=110, time=98.0,  type="plsive", mdur=46.0, ndur=98.0,  noi_r=0.80),
    "d":   letter(F1=270, F2=1500, F3=2400, width=100, time=83.0,  type="plsive", mdur=54.0, ndur=83.0,  noi_r=0.45),
    "k":   letter(F1=320, F2=2300, F3=2500, width=115, time=94.0,  type="plsive", mdur=49.0, ndur=94.0,  noi_r=0.85),
    "g":   letter(F1=280, F2=2300, F3=2400, width=105, time=83.0,  type="plsive", mdur=55.0, ndur=83.0,  noi_r=0.45),
    "t͡s": letter(F1=320, F2=1800, F3=2600, width=110, time=128.0, type="plsive", mdur=87.0, ndur=128.0, noi_r=0.80),
    "d͡z": letter(F1=290, F2=1800, F3=2600, width=105, time=100.0, type="plsive", mdur=65.0, ndur=100.0, noi_r=0.55),
    "t͡ʂ": letter(F1=350, F2=2100, F3=2500, width=115, time=124.0, type="plsive", mdur=84.0, ndur=124.0, noi_r=0.85),
    "d͡ʐ": letter(F1=310, F2=2100, F3=2500, width=110, time=103.0, type="plsive", mdur=67.0, ndur=103.0, noi_r=0.60),
    "t͡ɕ": letter(F1=300, F2=2700, F3=3000, width=110, time=125.0, type="plsive", mdur=83.0, ndur=125.0, noi_r=0.80),
    "d͡ʑ": letter(F1=280, F2=2700, F3=3000, width=105, time=98.0,  type="plsive", mdur=71.0, ndur=98.0,  noi_r=0.55),

    # =========================================================================
    # SPÓŁGŁOSKI SZCZELINOWE I PÓŁOTWARTE / PŁYNNE ("normal")
    # =========================================================================
    # IPA    F1    F2    F3    width  time   type      mdur  ndur  noi_r
    "f":   letter(F1=300, F2=1000, F3=2300, width=120, time=122.0, type="normal", mdur=58.0, ndur=122.0, noi_r=0.90),
    "v":   letter(F1=280, F2=1000, F3=2200, width=105, time=82.0,  type="normal", mdur=50.0, ndur=82.0,  noi_r=0.50),
    "s":   letter(F1=350, F2=1700, F3=2600, width=110, time=132.0, type="normal", mdur=86.0, ndur=132.0, noi_r=0.92),
    "z":   letter(F1=300, F2=1700, F3=2600, width=100, time=107.0, type="normal", mdur=73.0, ndur=107.0, noi_r=0.55),
    "ʂ":   letter(F1=380, F2=1800, F3=2400, width=115, time=152.0, type="normal", mdur=93.0, ndur=152.0, noi_r=0.92),
    "ʐ":   letter(F1=320, F2=1800, F3=2400, width=105, time=106.0, type="normal", mdur=75.0, ndur=106.0, noi_r=0.60),
    "ɕ":   letter(F1=300, F2=2700, F3=2900, width=110, time=130.0, type="normal", mdur=85.0, ndur=130.0, noi_r=0.88),
    "ʑ":   letter(F1=280, F2=2300, F3=2700, width=100, time=115.0, type="normal", mdur=82.0, ndur=115.0, noi_r=0.55),
    "x":   letter(F1=400, F2=2300, F3=2400, width=120, time=100.0, type="normal", mdur=55.0, ndur=100.0, noi_r=0.90),
    "r":   letter(F1=420, F2=1700, F3=2400, width=85,  time=73.0,  type="normal", mdur=43.0, ndur=73.0,  noi_r=0.15),
    "l":   letter(F1=360, F2=1500, F3=2600, width=80,  time=72.0,  type="normal", mdur=41.0, ndur=72.0,  noi_r=0.05),
    "w":   letter(F1=310, F2=750,  F3=2300, width=80,  time=79.0,  type="normal", mdur=46.0, ndur=79.0,  noi_r=0.05),
    "j":   letter(F1=270, F2=2250, F3=2950, width=75,  time=81.0,  type="normal", mdur=47.0, ndur=81.0,  noi_r=0.04),
}
















'''
letters = {
    'a': letter(620, 1315, 50, 1, 0), 
    'i': letter(270, 2250, 10, 3, 0),
    'e': letter(500, 1800, 50, 2, 0)       
           }
'''













