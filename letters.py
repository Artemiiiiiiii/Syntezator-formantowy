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
    def __init__(self, F1, F2, F3 , B1, B2, B3, time,type,mdur,ndur,noi_r, A2=None, A3=None, A4=None, A5=None, A6=None, AB=None):
        self.type=type#important for rules:nastal,plsive,normal 
        #if plosive amps should be louder
        #if nastal anti-resonator should be used
        self.F1 = F1
        self.F2 = F2
        self.F3 = F3
        self.B1 = B1
        self.B2 = B2
        self.B3 = B3
        self.time = time

        self.noise_ratio=noi_r
        self.min_dur=mdur
        self.norm_dur=ndur
        self.A2 = A2
        self.A3 = A3
        self.A4 = A4
        self.A5 = A5
        self.A6 = A6
        self.AB = AB

phoneme_lut: dict[str, letter] = {

    "w":   letter(F1=220, F2=1100, F3=2080, B1=60,  B2=90,  B3=120, time=85.0,  type="normal", mdur=45.0, ndur=85.0,  noi_r=0.50, A2=0, A3=0,  A4=0,  A5=0,    A6=0,  AB=57),
    "j":   letter(F1=260, F2=2070, F3=3020, B1=40,  B2=250, B3=500, time=70.0, type="normal",  mdur=40.0, ndur=70.0,  noi_r=0.04),  # w tabeli [y]
    "r":   letter(F1=310, F2=1060, F3=1380, B1=70,  B2=100, B3=120, time=55.0, type="normal",  mdur=28.0, ndur=55.0,  noi_r=0.12),
    "l":   letter(F1=310, F2=1050, F3=2880, B1=50,  B2=100, B3=280, time=75.0, type="normal",  mdur=40.0, ndur=75.0,  noi_r=0.00),

    "f":   letter(F1=340, F2=1100, F3=2080, B1=200, B2=120, B3=150, time=115.0, type="normal", mdur=55.0, ndur=115.0, noi_r=0.90, A2=0, A3=0,  A4=0,  A5=0,    A6=0,  AB=57),
    "v":   letter(F1=220, F2=1100, F3=2080, B1=60,  B2=90,  B3=120, time=85.0,  type="normal", mdur=45.0, ndur=85.0,  noi_r=0.50, A2=0, A3=0,  A4=0,  A5=0,    A6=0,  AB=57),
    "θ":   letter(F1=320, F2=1290, F3=2540, B1=200, B2=90,  B3=200, time=115.0, type="normal", mdur=55.0, ndur=115.0, noi_r=0.88, A2=0, A3=0,  A4=0,  A5=None, A6=28, AB=48),
    "ð":   letter(F1=270, F2=1290, F3=2540, B1=60,  B2=80,  B3=170, time=85.0,  type="normal", mdur=45.0, ndur=85.0,  noi_r=0.48, A2=0, A3=0,  A4=0,  A5=0,    A6=28, AB=48),
    "s":   letter(F1=320, F2=1390, F3=2530, B1=200, B2=80,  B3=200, time=125.0, type="normal", mdur=65.0, ndur=125.0, noi_r=0.92, A2=0, A3=0,  A4=0,  A5=0,    A6=52, AB=0),
    "z":   letter(F1=240, F2=1390, F3=2530, B1=70,  B2=60,  B3=180, time=95.0,  type="normal", mdur=50.0, ndur=95.0,  noi_r=0.55, A2=0, A3=0,  A4=0,  A5=0,    A6=52, AB=0),
    "ʃ":   letter(F1=300, F2=1840, F3=2750, B1=200, B2=100, B3=300, time=140.0, type="normal", mdur=75.0, ndur=140.0, noi_r=0.92, A2=0, A3=57, A4=48, A5=48,   A6=46, AB=0),  # w tabeli [š]

    "t͡ʃ": letter(F1=350, F2=1800, F3=2820, B1=200, B2=90,  B3=300, time=125.0, type="plosive", mdur=70.0, ndur=125.0, noi_r=0.85, A2=0, A3=44, A4=60, A5=53, A6=53, AB=0),  # w tabeli [č]
    "d͡ʒ": letter(F1=260, F2=1800, F3=2820, B1=60,  B2=80,  B3=270, time=100.0, type="plosive", mdur=55.0, ndur=100.0, noi_r=0.58, A2=0, A3=44, A4=60, A5=53, A6=53, AB=0),  # w tabeli [ǰ]

    "p":   letter(F1=400, F2=1100, F3=2150, B1=300, B2=150, B3=220, time=75.0, type="plosive", mdur=35.0, ndur=75.0,  noi_r=0.75, A2=0, A3=0,  A4=0,  A5=0,  A6=0,  AB=63),
    "b":   letter(F1=200, F2=1100, F3=2150, B1=60,  B2=110, B3=130, time=65.0, type="plosive", mdur=30.0, ndur=65.0,  noi_r=0.22, A2=0, A3=0,  A4=0,  A5=0,  A6=0,  AB=63),
    "t":   letter(F1=400, F2=1600, F3=2600, B1=300, B2=120, B3=250, time=55.0, type="plosive", mdur=35.0, ndur=75.0,  noi_r=0.80, A2=0, A3=30, A4=45, A5=57, A6=63, AB=0),
    "d":   letter(F1=200, F2=1600, F3=2600, B1=60,  B2=100, B3=170, time=65.0, type="plosive", mdur=30.0, ndur=65.0,  noi_r=0.22, A2=0, A3=47, A4=60, A5=62, A6=60, AB=0),
    "k":   letter(F1=300, F2=1990, F3=2850, B1=250, B2=160, B3=330, time=80.0, type="plosive", mdur=38.0, ndur=80.0,  noi_r=0.85, A2=0, A3=53, A4=43, A5=45, A6=45, AB=0),
    "g":   letter(F1=200, F2=1990, F3=2850, B1=60,  B2=150, B3=280, time=65.0, type="plosive", mdur=30.0, ndur=65.0,  noi_r=0.22, A2=0, A3=53, A4=43, A5=45, A6=45, AB=0),

    "m":   letter(F1=480, F2=1270, F3=2130, B1=40,  B2=200, B3=200, time=85.0, type="nasal",   mdur=45.0, ndur=85.0,  noi_r=0.00),
    "n":   letter(F1=480, F2=1340, F3=2470, B1=40,  B2=300, B3=300, time=85.0, type="nasal",   mdur=45.0, ndur=85.0,  noi_r=0.00),

    "i":   letter(F1=310, F2=2020, F3=2960, B1=45,  B2=200, B3=400, time=115.0, type="normal", mdur=60.0, ndur=115.0, noi_r=0.00),
    "y":   letter(F1=400, F2=1800, F3=2570, B1=50,  B2=100, B3=140, time=115.0, type="normal", mdur=60.0, ndur=115.0, noi_r=0.00),
    "e":   letter(F1=480, F2=1720, F3=2520, B1=70,  B2=100, B3=200, time=120.0, type="normal", mdur=65.0, ndur=120.0, noi_r=0.00),
    "ɛ":   letter(F1=530, F2=1680, F3=2500, B1=60,  B2=90,  B3=200, time=120.0, type="normal", mdur=65.0, ndur=120.0, noi_r=0.00),
    "æ":   letter(F1=620, F2=1660, F3=2430, B1=70,  B2=150, B3=320, time=125.0, type="normal", mdur=70.0, ndur=125.0, noi_r=0.00),
    "ɑ":   letter(F1=700, F2=1220, F3=2600, B1=130, B2=70,  B3=160, time=125.0, type="normal", mdur=75.0, ndur=125.0, noi_r=0.00),
    "ɔ":   letter(F1=600, F2=990,  F3=2570, B1=90,  B2=100, B3=80,  time=115.0, type="normal", mdur=65.0, ndur=115.0, noi_r=0.00),
    "ʌ":   letter(F1=620, F2=1220, F3=2550, B1=80,  B2=50,  B3=140, time=110.0, type="normal", mdur=60.0, ndur=110.0, noi_r=0.00),
    "o":   letter(F1=540, F2=1100, F3=2300, B1=80,  B2=70,  B3=70,  time=120.0, type="normal", mdur=65.0, ndur=120.0, noi_r=0.00),
    "ʊ":   letter(F1=450, F2=1100, F3=2350, B1=80,  B2=100, B3=80,  time=110.0, type="normal", mdur=60.0, ndur=110.0, noi_r=0.00),
    "u":   letter(F1=350, F2=1250, F3=2200, B1=65,  B2=110, B3=140, time=115.0, type="normal", mdur=60.0, ndur=115.0, noi_r=0.00),
    "ɚ":   letter(F1=470, F2=1270, F3=1540, B1=100, B2=60,  B3=110, time=120.0, type="normal", mdur=65.0, ndur=120.0, noi_r=0.00),
    "a":   letter(F1=660, F2=1200, F3=2550, B1=100, B2=70,  B3=200, time=145.0, type="normal", mdur=85.0, ndur=145.0, noi_r=0.00),
    # "a":   letter(F1=640, F2=1230, F3=2550, B1=80,  B2=70,  B3=140, time=145.0, type="normal", mdur=85.0, ndur=145.0, noi_r=0.00),
    # "o":   letter(F1=550, F2=960,  F3=2400, B1=80,  B2=50,  B3=130, time=140.0, type="normal", mdur=80.0, ndur=140.0, noi_r=0.00),
    "ą":   letter(F1=560, F2=980,  F3=2500, B1=90,  B2=110, B3=120, time=130.0, type="normal",  mdur=70.0, ndur=130.0, noi_r=0.00),  
    "ę":   letter(F1=510, F2=1660, F3=2480, B1=75,  B2=100, B3=200, time=125.0, type="normal",  mdur=65.0, ndur=125.0, noi_r=0.00),  
    "rz":  letter(F1=300, F2=1840, F3=2750, B1=120, B2=90,  B3=240, time=110.0, type="normal",  mdur=55.0, ndur=110.0, noi_r=0.60, A2=0, A3=50, A4=45, A5=45, A6=44, AB=0),
    "ż":   letter(F1=280, F2=1840, F3=2750, B1=110, B2=90,  B3=240, time=110.0, type="normal",  mdur=55.0, ndur=110.0, noi_r=0.62, A2=0, A3=50, A4=45, A5=45, A6=44, AB=0),
    "ch":  letter(F1=350, F2=1500, F3=2500, B1=220, B2=140, B3=220, time=115.0, type="normal",  mdur=55.0, ndur=115.0, noi_r=0.88, A2=0, A3=40, A4=45, A5=45, A6=42, AB=52),
    "ó":   letter(F1=350, F2=1250, F3=2200, B1=65,  B2=110, B3=140, time=115.0, type="normal",  mdur=60.0, ndur=115.0, noi_r=0.00),  
    "sz":  letter(F1=300, F2=1840, F3=2750, B1=200, B2=100, B3=300, time=140.0, type="normal",  mdur=75.0, ndur=140.0, noi_r=0.92, A2=0, A3=57, A4=48, A5=48, A6=46, AB=0), 
    "cz":  letter(F1=350, F2=1800, F3=2820, B1=200, B2=90,  B3=300, time=125.0, type="plosive", mdur=70.0, ndur=125.0, noi_r=0.85, A2=0, A3=44, A4=60, A5=53, A6=53, AB=0), 
    "h":  letter(F1=350, F2=1500, F3=2500, B1=220, B2=140, B3=220, time=115.0, type="normal",  mdur=55.0, ndur=115.0, noi_r=0.88, A2=0, A3=40, A4=45, A5=45, A6=42, AB=52),
    "ł":   letter(F1=290, F2=610,  F3=2150, B1=50,  B2=80,  B3=60,  time=75.0, type="normal",  mdur=42.0, ndur=75.0,  noi_r=0.04),  
}