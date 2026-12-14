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






        #varying:
        #maybe amp later











class events:


    def __init__(self,ty,dur):
        self.fin_duration=dur
        self.event_type=ty#whitespace,transition between letters, letter
        












